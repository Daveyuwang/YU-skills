import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

try:
    import pymupdf
except ModuleNotFoundError:
    pymupdf = None


SCRIPT = Path(__file__).resolve().parents[1] / "skills/research-writing/scripts/submission_pdf.py"


@unittest.skipUnless(pymupdf, "install PyMuPDF to exercise the submission helper")
class SubmissionPDF(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.source = Path(folder.name) / "paper.pdf"
        self.output = self.source.with_name("submission.pdf")

    def build(self, *, alias=False, **save):
        with pymupdf.open() as doc:
            page = doc.new_page(width=360, height=200)
            page.insert_text((20, 35), "runs/best\ndata.arrow\ncommit a12c47e\nC:\\work\\test")
            page.insert_link({"kind": pymupdf.LINK_URI, "uri": "https://example.org/",
                              "from": pymupdf.Rect(10, 10, 90, 40)})
            doc.new_page(width=360, height=200).insert_text((20, 40), "实验设置", fontname="china-s")
            doc[1].insert_text((65, 40), "run.py")
            doc.set_metadata({"author": "Private Author"})
            doc.set_xml_metadata('<x:xmpmeta xmlns:x="adobe:ns:meta/">Private Author</x:xmpmeta>')
            ref = doc.xref_get_key(doc.pdf_catalog(), "Metadata")[1]
            doc.xref_set_key(doc[0].xref, "Metadata", ref)
            resources = int(doc.xref_get_key(doc[0].xref, "Resources")[1].split()[0])
            doc.xref_set_key(resources, "Properties/MC0",
                             f"<< /Metadata {ref} /Keep (ok) >>")
            doc.xref_set_key(doc[1].xref, "Extra", f"[ << /Metadata {ref} /Keep (ok) >> ]")
            if alias:
                doc.xref_set_key(doc[0].xref, "OtherReference", ref)
            doc.save(self.source, **save)

    def invoke(self, *args, success=True):
        result = subprocess.run([sys.executable, "-B", SCRIPT, self.source, *args],
                                env=dict(os.environ, PYTHONIOENCODING="cp1252"),
                                capture_output=True, timeout=20)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout.decode("utf-8") if success else result.stderr.decode(errors="replace")

    def test_read_only_scan_and_windows_output(self):
        self.build()
        original = self.source.read_bytes()
        report = self.invoke()
        for token in ("实验设置", "run.py", "a12c47e", "runs/best", "data.arrow", "C:\\work\\test"):
            self.assertIn(token, report)
        self.assertIn("Metadata references 4", report)
        self.assertEqual(self.source.read_bytes(), original)
        self.assertFalse(self.output.exists())

    def test_strip_nested_metadata_preserve_document_and_refuse_overwrite(self):
        self.build(use_objstms=1)
        original = self.source.read_bytes()
        self.invoke("--clean-copy", self.output)
        with pymupdf.open(self.source) as first, pymupdf.open(self.output) as last:
            self.assertEqual(last.xref_get_key(-1, "Info")[0], "null")
            self.assertFalse(last.get_xml_metadata())
            self.assertEqual(last.xref_get_key(last[0].xref, "Resources/Properties/MC0/Keep")[1], "ok")
            self.assertIn("Keep", last.xref_get_key(last[1].xref, "Extra")[1])
            for i in range(1, last.xref_length()):
                self.assertNotIn("/Metadata", last.xref_object(i))
                self.assertNotIn(b"Private Author", last.xref_stream(i) or b"")
            self.assertEqual(len(first), len(last))
            for a, b in zip(first, last):
                self.assertEqual(a.get_text(), b.get_text())
                self.assertEqual(a.get_pixmap().samples, b.get_pixmap().samples)
            self.assertEqual(last[0].get_links()[0]["uri"], "https://example.org/")
        saved = self.output.read_bytes()
        self.assertIn("Output exists", self.invoke("--clean-copy", self.output, success=False))
        self.assertEqual(self.output.read_bytes(), saved)
        self.assertEqual(self.source.read_bytes(), original)

    def test_refuse_surviving_metadata_stream_and_encrypted_input(self):
        self.build(alias=True)
        self.assertIn("Metadata remains", self.invoke("--clean-copy", self.output, success=False))
        self.assertFalse(self.output.exists())
        self.build(encryption=pymupdf.PDF_ENCRYPT_AES_256, owner_pw="owner")
        self.assertIn("unencrypted", self.invoke("--clean-copy", self.output, success=False))
        self.assertFalse(self.output.exists())
