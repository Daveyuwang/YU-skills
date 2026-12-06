# Method Examples

These excerpts come from YU's method notes and show the moves that the
[Methods guide](method-writing.md) describes. Most come from computer vision
papers, but the moves do not depend on the field.

Use them while drafting or reviewing:

1. Pick the example whose situation matches the section or paragraph.
2. Read its **Moves** and find the sentence in the draft that makes each move.
   A move with no sentence is a gap; a sentence that makes no move is a
   candidate to cut or to move to implementation details.
3. Write or fix the sentence with the same move in the paper's own terms
   (**Apply it**). Borrow the move, not the vocabulary, and never copy the
   example's wording into a manuscript.
4. In a review, name the example each suggested fix follows.

## 1. Overview: the setting in one or two sentences

[Neural Body](https://arxiv.org/abs/2012.15838):

> Given a sparse multi-view video of a performer, our task is to generate a
> free-viewpoint video of the performer.

6DoF pose estimation (running example in YU's notes):

> Given an image, the task of pose estimation is to detect objects and
> estimate their orientations and translations in the 3D space.

**Moves.** "Given [input], the task is to [output]." Nothing else: no
motivation, no prior work.
**Apply it.** The first sentence of the Methods section should let a reader
name the input and the output. If the draft opens with notation or a
motivation paragraph, move the setting sentence to the front.

## 2. Overview: the core contribution in one or two sentences

[Neural Scene Flow Fields](https://arxiv.org/abs/2011.13084) (attributed by
content; the notes do not name it):

> We build upon prior work for static scenes [46], to which we add the notion
> of time, and estimate 3D motion by explicitly modeling forward and backward
> scene flow as dense 3D vector fields.

[Deep Snake](https://arxiv.org/abs/2001.01629):

> Inspired by [21, 25], we perform object segmentation by deforming an initial
> contour to match object boundary.

[PVNet](https://arxiv.org/abs/1812.11788):

> Inspired by recent methods [29, 30, 36], we estimate the object pose using a
> two-stage pipeline: we first detect 2D object keypoints using CNNs and then
> compute 6D pose parameters using the PnP algorithm. Our innovation is in a
> new representation for 2D object keypoints as well as a modified PnP
> algorithm for pose estimation.

**Moves.** The reused basis is named and credited ("We build upon",
"Inspired by"). What the paper adds is stated against that basis ("to which
we add", "Our innovation is in"). The two are kept apart, so the reader knows
which parts are new.
**Apply it.** Check that the overview has one sentence for the basis and one
for the addition. If the draft describes the whole pipeline as if all of it
were new, credit the reused part and name the new part.

## 3. Overview: the figure and the subsection roadmap

> The overview of the proposed model is illustrated in Figure 3.

[Neural Body](https://arxiv.org/abs/2012.15838):

> Neural Body starts from a set of structured latent codes attached to the
> surface of a deformable human model (Section 3.1). The latent code at any
> location around the surface can be obtained with a code diffusion process
> (Section 3.2) and then decoded to density and color values by neural
> networks (Section 3.3).

[Dynamic MLP Maps](https://arxiv.org/abs/2304.06717) (attributed by content):

> In this section, we first describe how to model 3D scenes with MLP maps
> (Section 3.1). Then, Section 3.2 discusses how to represent volumetric
> videos with dynamic MLP maps. Finally, we introduce some strategies to speed
> up the rendering process (Section 3.3).

**Moves.** One sentence points to the pipeline figure. The roadmap then
follows the data: each subsection is a step of the process ("starts from",
"can be obtained", "then decoded"), not a heading in a list. The Neural Body
form tells the reader the whole forward pass before any detail.
**Apply it.** Read the roadmap without the section numbers. If it does not
describe the process from input to output, rewrite it in the Neural Body
form. Use only real figure and section numbers.

## 4. A module subsection

The notes give no excerpt for a subsection, only its order: motivation of
the module → module design (its forward process) → technical advantages of
the module. The design paragraph is the one to draft first.

**Moves.**
- Motivation, problem-driven: "Because [problem], we design [module] to
  [solve it]."
- Design: first the data structure or network structure that matters, then
  the forward process: "Given [input], we first [step], then [step], and
  finally obtain [output]."
- Advantage: why the design solves the problem, and what it gains over the
  alternative a reader would expect.

**Apply it.** For each subsection, mark the three parts in the draft. A
subsection whose design has no stated input and output, or whose motivation
names no problem, needs that sentence. The Deep Snake and Neural Body
excerpts in [introduction examples](introduction-examples.md) show design
and advantage sentences at introduction depth.

## 5. Notation: before and after

From YU's method notes (the after version is the published text of a 3D
tracking paper; the before version is a draft of the same passage):

Before:

> Given a monocular RGB video V comprised of {I1, I2, ..., In}, our goal is to
> estimate a dense and long range 3D trajectories Fi for arbitrary pixels
> Pi ∈ R², i = 1...N. For this input video, we will first use a MOE
> (monocular estimation) model M to estimate the depths map
> M(V) = {D1, D2, ..., Dn}. Our 3D tracker algorithm T takes the video, depth
> maps and selected pixel as input and output a consistent 3D trajectory for
> the tracked pixels T : (V, M(V), Pi) → Fi. …

After:

> Given a monocular video as input, our method tracks any given query pixels
> across the entire video. Different from prior methods that establish
> correspondences solely in the 2D space, we lift pixels to 3D using an
> off-the-shelf monocular depth estimator and perform tracking in a 3D space
> with richer and more spatially meaningful 3D contextual information,
> thereby enhancing the overall tracking performance.

**Moves.** The after version defines no symbol, because no formula in the
passage needs one. It states the input and output in words, then the
difference from prior methods and why it helps.
**Apply it.** For each symbol in an overview or motivation paragraph, find
the formula that uses it. Remove the symbols that no formula uses and say
the same thing in words. Keep a symbol the later text really depends on.

## 6. Overview before details: before and after

From the same notes and paper.

Before, the subsection opens directly with its first step:

> **Initialization of 3D trajectories.** For query pixels at a particular
> frame, we first attain their 3D positions with an inverse orthographic
> projection with the predicted depth map. … **Tokens of 3D points.** We
> construct tokens for points at 3D trajectories, which are fed into the
> transformer network to update their positions. …

After, an overview comes first:

> Given a set of query pixels in the query frame, Sec. 3.1 allows us to
> obtain their 3D locations and their corresponding triplane features. We now
> describe the process to estimate their 3D trajectories across the entire
> video.
>
> Following CoTracker [29], we partition the video into overlapping windows
> of length Ts. In each window, we iteratively estimate 3D trajectories for
> query points over M steps using a transformer. The final 3D trajectories
> are then propagated to the next window and updated, and this process
> continues until the end of the video.

**Moves.** The overview says what the previous subsection delivered, what
this one will do, and the whole procedure in three sentences (partition,
iterate in each window, propagate). The reused method is credited
("Following CoTracker"). The details can then follow.
**Apply it.** Read the first paragraph of each subsection. If it starts with
a step, a token definition or an equation, add an overview with these three
parts before it.

## 7. Information density

The notes illustrate wrong density with a paragraph that is meant to describe
"how I prepared for an important report":

> 昨天，我起床后，穿上了我最喜欢的蓝色T恤和牛仔裤。我仔细地刷了牙，……
> 我坐在餐桌前，享受着美味的早餐。我看了看时间，然后穿上鞋子，出门上班，
> 开始今天的工作。我今天要完成一个重要报告，这个报告对公司的未来发展至关
> 重要，但我只准备了几个小时。

**Moves.** Only the last sentence is about the stated subject. Everything
before it is routine detail.
**Apply it.** State what the subsection is for (usually the contribution-
bearing choice). Count the sentences spent on it against the sentences spent
on routine steps. If the routine steps take more room, compress them or move
them to implementation details, and expand the part that carries the
contribution.

For a broken line of thought, see the worked check in
[flow review](flow-review.md).
