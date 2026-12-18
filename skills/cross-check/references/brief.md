# Review brief

Adapt this prompt to the decision. The script supplies the read-only reviewer
rules. Preserve any required response schema, including ARIS verdicts.

```markdown
# Review <subject>

## Decision and acceptance criteria
<What outcome matters? Which requirement or observation could rule it out?>
<Quote decisive user wording with its source. Label paraphrases.>

## Materials and boundaries
<Working directory, paths, diff range, raw evidence, reproduction commands.>
<Settled decisions, constraints and exclusions that affect interpretation.>

## Claims to test
<Claim and supporting evidence. Look for a counterexample or missed case.>

## Deliverable
Give a verdict supported by primary evidence. Prioritize issues that change
the decision. For each, identify the location, failing case, consequence
and check that would settle it. Separate observations from inferences.
State any material verification gap.
```

For a follow-up, send the new evidence, disputed finding or fix and the
question that remains open.
