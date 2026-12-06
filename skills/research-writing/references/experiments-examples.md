# Experiments Examples

These examples come from YU's experiments notes. The notes link the papers;
the descriptions below were taken from each paper's experiments section, so
an agent can compare a plan or draft with them without opening the PDFs.
Most are computer vision papers, but the designs do not depend on the field.

Use them while planning experiments or reviewing an experiments section:

1. Pick the example whose situation matches (no baseline, a main ablation,
   per-module ablations, a demo).
2. Read its **Design** and check whether the plan or draft has each element.
3. Carry the design over in the paper's own terms (**Apply it**), and in a
   review name the example a suggested experiment follows.

## 1. Comparisons when the task is new: variants of the method

[NeRF in the Wild](https://arxiv.org/abs/2008.02268), Section 5:

**Design.** Besides two external methods, the baselines include two
ablations of the method itself: NeRF-A removes the transient head and NeRF-U
removes the appearance embedding. The full method is the composition of the
two, so each variant shows what one of the two additions handles. The paper
also says which nearby work it leaves out and why (it restricts baselines to
methods that can extrapolate well beyond the dataset's views).
**Apply it.** When no method addresses the exact task, build variants that
each keep one of the paper's additions, and pair them with the closest
external methods. State why an obvious external method is not compared. The
variants show what each addition does; superiority over external methods
still needs the external rows.

## 2. The main ablation: one table for the core contributions

[NeRF](https://arxiv.org/abs/2003.08934), Section 6.4, Table 2:

**Design.** One table, with the full model as the reference row. A minimal
model without the three components (positional encoding, view dependence,
hierarchical sampling) comes first, then rows that remove one component at a
time from the full model. Further rows vary the number of input images and
the maximum encoding frequency. The text reads the rows in groups and ranks
the components by their effect.

[Dynamic MLP Maps](https://arxiv.org/abs/2304.06717), Section 5.2, Tables 1
and 2:

**Design.** Table 1 asks what contributes to rendering quality: it starts
from a simple baseline and swaps in one component at a time, so each step
isolates one contribution (hash tables, then MLP maps). Table 2 then varies
design choices such as map resolution and reports rendering time next to
quality. The text explains a result that runs against expectation (higher
resolution does not help) with a plausible cause.

[Learning Neural Volumetric Representations of Dynamic Humans in Minutes](https://arxiv.org/abs/2302.12237),
Section 4.3.1, Table 2(a):

**Design.** Each proposed component is removed in turn ("Ours w/o Part",
"Ours w/o UV") under a fixed training budget, and a removed variant is given
a similar parameter count to keep the comparison fair. The text gives the
reason each removal hurts.

**Apply it.** List the paper's core contributions and build one table in
which each row removes or replaces one of them against the full method, with
a matching qualitative figure when the output is visual. Control what would
otherwise explain the difference (training budget, parameter count). Order
the text by effect size and give a reason for each effect.

## 3. Smaller ablations: one table per module

[Learning Neural Volumetric Representations of Dynamic Humans in Minutes](https://arxiv.org/abs/2302.12237),
Section 4.3, Table 2(b):

**Design.** A separate table tests the input of one module, the motion
parameterization, against three alternative inputs (positional encoding,
coordinates with a per-frame latent code, coordinates with pose parameters).
The section also measures stability: the time to reach a fixed quality, over
five runs, with mean and standard deviation.

**Apply it.** For each module with a design choice a reviewer would
question, give a small table of the alternatives. Typical tables are
sensitivity to a hyperparameter, sensitivity to input quality, and the
effect of dropping one design choice. Readers care most about the core
contributions and are curious whether the design choices really help, so the
main table answers the first and the small tables the second.

## 4. Demos and applications: new, harder data

YU's notes treat demos as closely tied to a paper's impact. After the method
works on its target data, run it on more, newer and harder data to find its
limits: readers want to see how far a method can go, and showing it is a real
contribution. Aim the demo at the downstream research community and work out
what they care about. An interactive demo (for example on Hugging Face) also
draws attention to the paper.

Examples in the notes:

- [Vid2Avatar](https://github.com/MoyGcc/vid2avatar)
  ([paper](https://arxiv.org/abs/2302.11566)) reconstructs avatars from
  monocular in-the-wild videos, such as phone recordings, which shows the
  method beyond controlled capture.
- The notes judge that Neural Body's street-dance data mattered for its
  standing, and that results on multi-person data would have shown more
  possibilities. They also say AniNeRF would have had more impact with a
  harder data demo. These are the notes' own assessments.

**Apply it.** Ask what data the downstream community would most like to see
the method handle, and whether a harder case is within reach. Describe the
input, conditions and any selection with the demo. A demo shows what the
method can do under those conditions; it does not by itself establish
typical performance.
