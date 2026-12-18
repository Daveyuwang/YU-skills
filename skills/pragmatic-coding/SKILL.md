---
name: pragmatic-coding
description: >-
  Use YU's coding conventions to implement a feature, fix a bug, refactor,
  review code, choose tests, or organize a repo or README. Prefer simple
  changes and targeted verification. Use for 修 bug、重构、代码审查 and 项目结构.
---

# Pragmatic Coding

Deliver the requested behavior in the existing project. For review only,
report supported defects with locations, consequences and evidence, or say
what passed and what remains untested.

## Scope the change

Use the public interface, real inputs and project conventions to establish
expected behavior. Preserve supported paths and unrelated edits. Fix the
cause with the simplest maintainable change that fits the architecture.
Add dependencies, abstractions, validation or migration code when an actual
requirement or failure warrants them. Match security to exposure and risk.

For project layout, reproducibility or README work, see
[repository design](references/repository-design.md). Keep scratch files
out of source directories. Document the final behavior and decisions that
matter to maintainers. Respect attribution requirements.

## Verify behavior

Reproduce the failure or establish a baseline where feasible. Exercise the
changed path through its usual entry point with representative inputs.
Compare the actual output with an independent expectation. Check relevant
edge cases and regressions. A focused test can isolate a defect. A mock or
a startup check alone leaves real integration unverified.

Diagnose failures, correct in-scope defects and repeat the affected checks.
Run required tests and widen coverage when a shared change or uncertainty
warrants it. Distinguish pre-existing failures from regressions. State any
material gap between what was tested and what the user needs.

Adapted from [HERO Anti-OverDefense](https://github.com/wanshuiyin/HERO-Anti-OverDefense);
its MIT notice is in [LICENSE-HERO.txt](LICENSE-HERO.txt).
