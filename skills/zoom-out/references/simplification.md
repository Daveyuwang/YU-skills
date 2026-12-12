# Simplification

> the burden of proof is on keeping things, not on removing them.

Ask what would fail if a part disappeared. Try the change in a reversible
copy. Keep safeguards that protect real requirements, including rare but
costly failures. A short trial may never encounter the event they cover.

Use a twofold to fourfold reduction as a thought experiment. If this had
half as many steps or a quarter as many exceptions, what would we lose?
Count what people must learn, maintain, or decide. Fewer lines can still
mean more places to look.

## Software and data

Trace one object through creation, updates, storage, and use. Identify who
owns each fact. Eliminate redundant copies, conversions, and parallel paths
where they describe the same thing. Preserve meaningful distinctions such
as a current balance and a transaction history.

- Replace flags that allow impossible combinations with explicit states.
  Where the language supports it, let the type checker flag unhandled cases.
- Compare a direct implementation with the framework or configuration
  layer. Look for a real second use before preserving flexibility.
- Test caches, retries, and queues under representative load and failure
  conditions. Measure latency, errors, and lost work before deciding.
- Before a rewrite, capture expected behavior from actual requests and
  inputs. Separate intentional bug fixes from behavior-preserving changes
  so a difference has a clear explanation.

## Instructions, documents, and processes

Put purpose, audience, and the decision first. Keep each fact in one
authoritative place. For each rule, find the failure it prevents. Merge
duplicates and remove rules that restate defaults or turn a single incident
into a permanent restriction. Keep examples clearly illustrative.

For a document or deck, try cutting half the sections. Give each slide one
job. Keep qualifications that change the claim. For a process, trace the
last few real cases. Which approvals changed a decision, caught an error,
or met a genuine obligation? Which merely passed information along?

## Catch generic work before delivery

Compare the result with strong work made for the same audience. Look up
recurring complaints about AI-generated work in this medium. Then try
swapping in another project's name. Which conclusions, examples, visuals,
or recommendations would still fit unchanged? Check whether they earn
their space. Replace interchangeable material with evidence or language
from this project, or remove it.

Watch for the same pattern in data and code. A tidy example can erase a
real exception, and a generated abstraction can force unrelated cases into
one shape. If successive drafts repeat the same weakness, change the source
material, representation, or method and inspect a new result.

## What people see

Show the main result and next decision first. Reveal detail as it becomes
useful. Remove generic headlines and decorations that compete for attention.

Capture and inspect screenshots at each relevant size, including phone,
laptop, and large display where applicable. Check alignment, consistent
labels, clipping, overlap, and shifts between states. Give a fresh reader
two seconds with the first view. Ask what they noticed and what they would
do next. If the answer is unclear, simplify the view and try again.

For an interface, click through each main screen from a fresh start. Try
slow loading, repeated clicks, dismissal, and recovery from an error.
Watch for accidental text selection, lost context, and unexpected
navigation. Show real progress and prevent duplicate actions. Recheck
the affected states after a fix. If you could only inspect a static
image, say which interactions remain untested.
