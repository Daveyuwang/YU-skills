"""User-scoped launch integrations for macOS and Windows."""
import json
import os
from pathlib import Path
import plistlib
import shlex
import shutil
import subprocess
import sys

from auto_sync import CONFIG, HOME, read, save
import sync

LABEL = "com.daveyuwang.yu-skills"
TITLE = "Codex (YU Sync)"
PLIST = Path.home() / "Library/LaunchAgents" / (LABEL + ".plist")
MAC_APP = Path.home() / "Applications" / (TITLE + ".command")


def hook(path, old, new):
    """Only edit our own SessionStart entry. Preserve other hook definitions."""
    before = path.read_bytes() if path.exists() else b""
    data = json.loads(before.decode("utf-8-sig")) if before else {}
    hooks = data.setdefault("hooks", {})
    entries = hooks.get("SessionStart", [])
    if old is not None and old != new:
        entries = [e for e in entries if e != old]
    if new and new not in entries:
        entries.append(new)
    if entries:
        hooks["SessionStart"] = entries
    else:
        hooks.pop("SessionStart", None)
    if data != (json.loads(before.decode("utf-8-sig")) if before else {}):
        path.parent.mkdir(parents=True, exist_ok=True)
        sync.apply_file(path, before, (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())


def mac(command, remove):
    if remove:
        PLIST.unlink(missing_ok=True)
        MAC_APP.unlink(missing_ok=True)
        return
    PLIST.parent.mkdir(parents=True, exist_ok=True)
    MAC_APP.parent.mkdir(parents=True, exist_ok=True)
    PLIST.write_bytes(plistlib.dumps({"Label": LABEL, "RunAtLoad": True,
                                     "ProgramArguments": command + ["--background"]}))
    MAC_APP.write_text("#!/bin/sh\nexec " + shlex.join(command + ["--launch"]) + "\n", encoding="utf-8")
    MAC_APP.chmod(0o700)
    print(f"Login agent: {PLIST}\nLaunch shortcut: {MAC_APP}")


def windows(command, remove):
    # Use a logon shortcut if Windows disallows registering a per-user task.
    script = r"""
$ErrorActionPreference = 'Stop'
$user = [Security.Principal.WindowsIdentity]::GetCurrent().Name
$name = 'YU Skills Sync ' + [Security.Principal.WindowsIdentity]::GetCurrent().User.Value
$menu = Join-Path ([Environment]::GetFolderPath('Programs')) 'Codex (YU Sync).lnk'
$login = Join-Path ([Environment]::GetFolderPath('Startup')) 'YU Skills Sync.lnk'
function Set-YuShortcut($path, $arguments) {
    $lnk = (New-Object -ComObject WScript.Shell).CreateShortcut($path)
    $lnk.TargetPath = $env:YU_EXE
    $lnk.Arguments = $arguments
    $lnk.WorkingDirectory = $env:YU_DIR
    $lnk.Save()
}
if ($env:YU_REMOVE -eq '1') {
    if (Get-ScheduledTask -TaskName $name -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $name -Confirm:$false
    }
    foreach ($link in @($menu, $login)) {
        if (Test-Path -LiteralPath $link) { Remove-Item -LiteralPath $link }
    }
} else {
    Set-YuShortcut $menu ($env:YU_ARGS + ' --launch')
    Write-Output "Launch shortcut: $menu"
    $argsLogin = $env:YU_ARGS + ' --background'
    try {
        $action = New-ScheduledTaskAction -Execute $env:YU_EXE -Argument $argsLogin -WorkingDirectory $env:YU_DIR
        $trigger = New-ScheduledTaskTrigger -AtLogOn -User $user
        $principal = New-ScheduledTaskPrincipal -UserId $user -LogonType Interactive -RunLevel Limited
        $settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
        Register-ScheduledTask -TaskName $name -Action $action -Trigger $trigger -Principal $principal -Settings $settings -Force | Out-Null
        if (Test-Path -LiteralPath $login) { Remove-Item -LiteralPath $login }
        Write-Output "Login task: $name"
    } catch {
        Set-YuShortcut $login $argsLogin
        Write-Output "Login shortcut: $login"
    }
}
"""
    exe = Path(command[0]).with_name("pythonw.exe")
    env = dict(os.environ, YU_EXE=str(exe) if exe.exists() else command[0],
               YU_ARGS=subprocess.list2cmdline(command[1:]), YU_DIR=str(HOME), YU_REMOVE=str(int(remove)))
    subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script], env=env, check=True)


def platform_setup(command, remove=False):
    if sys.platform == "darwin":
        mac(command, remove)
    elif os.name == "nt":
        windows(command, remove)
    elif not remove:
        print("Session hook only on Linux. Use --update from a login script for preloading.")


def enable(agent, origin):
    previous = read(CONFIG)
    path = sync.home_for("codex") / "hooks.json"
    if previous and previous["hook_file"] != str(path):
        raise ValueError("Disable automatic sync for the previous profile first.")
    command = [sys.executable, "-I", "-B", str(HOME / "sync.py")]
    entry = {"matcher": "startup|resume", "hooks": [{"type": "command", "async": True,
             "command": shlex.join([s.replace("\\", "/") for s in command] + ["--background"]),
             "timeout": 600, "statusMessage": "Checking YU Skills"}]}
    # Preserve executable lookup in non-interactive login shells. No credentials.
    folders = [str(Path(shutil.which("git")).parent)]
    for a in sync.agents(agent):
        if a != "antigravity":
            folders.append(str(Path(sync.executable(a)).parent))
    env = {k: os.environ[k] for k in ("CODEX_BIN", "CLAUDE_BIN") if k in os.environ}
    env.update(CODEX_HOME=str(sync.home_for("codex")), CLAUDE_CONFIG_DIR=str(sync.home_for("claude")))
    for file in ("sync.py", "auto_sync.py", "startup.py"):
        shutil.copyfile(sync.ROOT / file, HOME / file)
    hook(path, previous.get("hook"), entry)
    try:
        platform_setup(command)
        save(CONFIG, dict(agent=agent, origin=origin, root=str(sync.ROOT), env=env, folders=folders,
                          hook_file=str(path), hook=entry))
    except Exception:
        hook(path, entry, previous.get("hook"))
        raise
    print("Enabled. Review the SessionStart command in Codex Settings > Hooks or /hooks.")


def disable(config):
    hook(Path(config["hook_file"]), config["hook"], None)
    platform_setup([sys.executable], remove=True)


def open_app():
    if sys.platform == "darwin":
        name = "Codex" if Path("/Applications/Codex.app").exists() else "ChatGPT"
        subprocess.run(["open", "-a", name], check=True)
    elif os.name == "nt":
        script = """$app = Get-AppxPackage OpenAI.Codex | Select-Object -First 1
if (!$app) { throw 'Codex desktop package is missing' }
Start-Process -FilePath ("shell:AppsFolder\\" + $app.PackageFamilyName + "!App")"""
        subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script], check=True)
    else:
        raise ValueError("Use --update followed by your Codex CLI.")
