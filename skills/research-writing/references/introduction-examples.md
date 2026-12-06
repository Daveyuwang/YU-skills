# Introduction Examples

These excerpts come from YU's introduction notes. Each one shows a move that
the [introduction](introduction-writing.md),
[challenge storyline](technical-challenge-storylines.md) and
[pipeline](pipeline-introduction.md) guides describe. Most come from computer
vision papers, but the moves do not depend on the field.

Use them while drafting or reviewing:

1. Pick the example whose situation matches the paper.
2. Read its **Moves** and find the sentence in the draft that makes each move.
   A move with no sentence is a gap; a sentence that makes no move is a
   candidate to cut.
3. Write or fix the sentence with the same move in the paper's own terms
   (**Apply it**). Borrow the move, not the vocabulary, and never copy the
   example's wording into a manuscript.
4. In a review, name the example each suggested fix follows.

Open the full paper when the context of an excerpt matters.

## 1. Openings

### Task, then application (the task is unfamiliar)

Running example in YU's notes (6DoF pose estimation):

> Object pose estimation aims to estimate object's orientation and translation
> relative to a canonical frame from a single image.
>
> Accurate pose estimation is essential for a variety of applications such as
> augmented reality, autonomous driving and robotic manipulation.

**Moves.** One sentence defines the task by its input and output. One sentence
names concrete applications.
**Apply it.** If a reader outside the subfield could not say what goes in and
what comes out, add the definition sentence before the applications.

### Application, then the setting (a new setting of a familiar task)

> Accurate pose estimation is essential for a variety of applications such as
> augmented reality, autonomous driving and robotic manipulation.
>
> This paper focuses on the specific setting of recovering the 6DoF pose of an
> object, i.e., rotation and translation in 3D, from a single RGB image of that
> object.

**Moves.** The broad application comes first. The setting sentence then fixes
the exact input and output, so later limitations can be stated against it.
**Apply it.** State the setting in one sentence with its inputs, outputs and
the condition that makes it new. Every limitation later in the introduction
should be checkable against that sentence.

### Application, then the challenge in the first paragraph

[ManhattanSDF](https://arxiv.org/abs/2205.02836):

> Reconstructing 3D scenes from multi-view images is a cornerstone of many
> applications such as augmented reality, robotics, and autonomous driving.
> Given input images, traditional methods [43, 44, 59] generally estimate the
> depth map for each image based on the multi-view stereo (MVS) algorithms and
> then fuse estimated depth maps into 3D models. Although these methods achieve
> successful reconstruction in most cases, they have difficulty in handling
> low-textured regions, e.g., floors and walls of indoor scenes, due to the
> unreliable stereo matching in these regions.

[Deep Snake](https://arxiv.org/abs/2001.01629):

> Instance segmentation is the cornerstone of many computer vision tasks, such
> as video analysis, autonomous driving, and robotic grasping, which require
> both accuracy and efficiency. Most of the state-of-the-art instance
> segmentation methods [18, 27, 5, 19] perform pixel-wise segmentation within a
> bounding box given by an object detector [36], which may be sensitive to the
> inaccurate bounding box. Moreover, representing an object shape as dense
> binary pixels generally results in costly post-processing.

**Moves.** Application in one sentence. What the dominant methods do, in one
sentence. Credit for what they achieve ("Although … in most cases"). The
limitation with a concrete case ("e.g., floors and walls") and its technical
cause ("due to the unreliable stereo matching").
**Apply it.** Use this opening only when one family of prior methods leads
straight to the challenge. Check that the limitation sentence has all three
parts: credit, concrete case, cause.

## 2. Challenge through prior methods (established task)

Running example in YU's notes, in order:

> This problem is quite challenging from many perspectives, including object
> detection under severe occlusions, variations in lighting and appearance, and
> cluttered background objects.
>
> Traditional methods have shown that pose estimation can be achieved by
> establishing the correspondences between an object image and the object
> model. They rely on hand-crafted features, which are not robust to image
> variations and background clutters.
>
> Deep learning based methods train end-to-end neural networks that take an
> image as input and output its corresponding pose. However, generalization
> remains as an issue, as it is unclear that such end-to-end methods learn
> sufficient feature representations for pose estimation.
>
> Some recent methods use CNNs to first regress 2D keypoints and then compute
> 6D pose parameters using the Perspective-n-Point (PnP) algorithm. In other
> words, the detected keypoints serve as an intermediate representation for
> pose estimation. Such two-stage approaches achieve state-of-the-art
> performance, thanks to robust detection of keypoints. However, these methods
> have difficulty in tackling occluded and truncated objects, since part of
> their keypoints are invisible. Although CNNs may predict these unseen
> keypoints by memorizing similar patterns, generalization remains difficult.

**Moves.** The general challenges set up why method families exist. Each
family gets the same three parts: what it does, what it achieved, and its
limitation with a cause ("However, … because/since …"). Each limitation
motivates the next family. The last family's limitation is exactly the
challenge the paper solves, and it is anticipated by the general challenges
(occlusion).
**Apply it.** List the families the draft discusses. For each, check the three
parts. Check that the chain ends on the paper's challenge, and drop any family
that does not move the chain forward.

The notes give a second form of the general-challenge sentence, which names a
single root cause instead of listing factors:

> This problem is particularly challenging due to the inherent ambiguity on
> acquiring human geometry, materials and motions from images.

**Apply it.** Use the list form when the method families respond to different
factors, and the root-cause form when they all respond to one.

## 3. An earlier version of the insight

[Deep Snake](https://arxiv.org/abs/2001.01629):

> An alternative shape representation is the object contour, which is a set of
> vertices along the object silhouette. In contrast to pixel-based
> representation, a contour is not limited within a bounding box and has fewer
> parameters. Such a contour-based representation has long been used in image
> segmentation since the seminal work by Kass et al., which is well known as
> snakes or active contours. … While many variants have been developed in
> literature, these methods are prone to local optima as the objective
> functions are handcrafted and typically nonconvex.

[ManhattanSDF](https://arxiv.org/abs/2205.02836):

> To improve the reconstruction of low-textured regions, a typical approach is
> leveraging the planar prior of manmade scenes, which has long been explored
> in literature. A renowned example is the Manhattanworld assumption, i.e., the
> surfaces of man-made scenes should be aligned with three dominant directions.
> … However, all of them focus on optimizing per-view depth maps instead of the
> full scene models in 3D space. As a result, depth estimation and plane
> segmentation could still be inconsistent among views, yielding suboptimal
> reconstruction quality as demonstrated by our experimental results in
> Section 5.3.
>
> There is a recent trend to represent 3D scenes as implicit neural
> representations and learn the representations from images with
> differentiable renderers. … Thanks to the welldefined surfaces of SDFs, they
> recover high-quality 3D geometries from images. However, these methods
> essentially rely on the multi-view photometric consistency to learn the SDFs.
> So they still suffer from poor performance in lowtextured planar regions, as
> shown in Figure 1, as many plausible solutions may satisfy the photometric
> constraint in low-textured planar regions.

**Moves.** The principle is named and credited as long explored, with why it
is attractive ("not limited within a bounding box and has fewer parameters").
The earlier uses then get a limitation with its cause ("handcrafted and
typically nonconvex", "per-view depth maps instead of the full scene"). A
recent family achieves something but still fails on the same case, which
leaves room for the paper to develop the principle.
**Apply it.** If the paper's idea has precedent, credit it in the draft and
state what the earlier uses could not do and why. The contribution is the new
way the idea is realized, not the idea itself.

## 4. A new task: why the goal is hard

[Seeing a Rose in Five Thousand Ways](https://arxiv.org/abs/2212.04965):

> In this work, our goal is to build a model that captures such object
> intrinsics from a single image. This problem is challenging for three
> reasons.
>
> First, we only have a single image. This makes our work fundamentally
> different from existing works on 3D-aware image generation models [8, 9, 27,
> 28], which typically require a large dataset of thousands of instances for
> training. In comparison, the single image contains at most a few dozen
> instances, making the inference problem highly under-constrained.
>
> Second, these already limited instances may vary significantly in pixel
> values. This is because they have different poses and illumination
> conditions, but neither of these factors are annotated or known. We also
> cannot resort to existing tools for pose estimation based on structure from
> motion, such as COLMAP [35], because the appearance variations violate the
> assumptions of epipolar geometry.
>
> Finally, the object intrinsics we aim to infer are probabilistic, not
> deterministic: no two roses in the natural world are identical, and we want
> to capture a distribution of their geometry, texture, and material to
> exploit the underlying multi-view information.

**Moves.** The goal comes first, then the count of difficulties. Each
difficulty states a constraint, why it arises and its consequence. When an
adjacent tool exists, the text says why it cannot be applied ("because the
appearance variations violate the assumptions of epipolar geometry").
**Apply it.** For a new task or setting, check that each difficulty in the
draft has its cause and its consequence, and that each nearby method the
reader would think of is ruled out with a reason.

## 5. Introducing the pipeline

### One contribution with several advantages

[Neural Body](https://arxiv.org/abs/2012.15838):

> In this paper, we introduce a novel implicit neural representation for
> dynamic humans, named Neural Body, to solve the challenge of novel view
> synthesis from sparse views. … For the implicit fields at different frames,
> instead of learning them separately, Neural Body generates them from the
> same set of latent codes. Specifically, we anchor a set of latent codes to
> the vertices of a deformable human model (SMPL in this work), namely that
> their spatial locations vary with the human pose. To obtain the 3D
> representation at a frame, we first transform the code locations based on
> the human pose, which can be reliably estimated from sparse camera views.
> Then, a network is designed to regress the density and color for any 3D
> point based on these latent codes. … This model is inspired by the latent
> variable model in statistics, which enables us to effectively integrate
> observations at different frames. Another advantage of the proposed method
> is that the deformable model provides a geometric prior (rough surface
> location) to enable more efficient learning of implicit fields.

**Moves.** Name and purpose tied to the challenge. The key idea in one
sentence, phrased as a contrast ("instead of learning them separately").
The steps with their inputs and outputs ("Specifically, …"). Each advantage
with the reason it arises.
**Apply it.** Check that the key idea fits in one or two sentences a reader
can follow without the method section, and that each claimed advantage says
why it follows from the design.

### Two contributions

[DreamBooth](https://arxiv.org/abs/2208.12242):

> To that end, we propose techniques to represent a given subject with rare
> token identifiers and fine-tune a pre-trained, diffusion-based text-to-image
> framework that operates in two steps; generating a low-resolution image from
> text and subsequently applying super-resolution (SR) diffusion models. … We
> first fine-tune the low-resolution text-toimage model with the input images
> and text prompts containing a unique identifier followed by the class name of
> the subject (e.g., "A [V] dog"). … In order to prevent overfitting and
> language drift [35, 40] that cause the model to associate the class name
> (e.g., "dog") with the specific instance, we propose an autogenous,
> class-specific prior preservation loss, which leverages the semantic prior on
> the class that is embedded in the model, and encourages it to generate
> diverse instances of the same class as our subject.

**Moves.** The second contribution is introduced through the problem the
first one creates (fine-tuning causes overfitting and language drift), so the
two read as one design.
**Apply it.** For a second contribution, write the sentence that says which
problem of the first it addresses. If no such problem exists, connect the two
through their shared goal instead of implying a dependency.

### A new module in an existing pipeline, motivated by an observation

[Deep Snake](https://arxiv.org/abs/2001.01629):

> In this paper, we propose a learning-based snake algorithm, named deep snake,
> for real-time instance segmentation. Inspired by previous methods [21, 25],
> deep snake takes an initial contour as input and deforms it by regressing
> vertex-wise offsets. Our innovation is introducing the circular convolution
> for efficient feature learning on a contour, as illustrated in Figure 1. We
> observe that the contour is a cycle graph that consists of a sequence of
> vertices connected in a closed cycle. Since every vertex has the same degree
> equal to two, we can apply the standard 1D convolution on the vertex
> features. Considering that the contour is periodic, deep snake introduces
> the circular convolution, which indicates that an aperiodic function (1D
> kernel) is convolved in the standard way with a periodic function (features
> defined on the contour). The kernel of circular convolution encodes not only
> the feature of each vertex but also the relationship among neighboring
> vertices. In contrast, the generic GCN performs pooling to aggregate
> information from neighboring vertices. The kernel function in our circular
> convolution amounts to a learnable aggregation function, which is more
> expressive and results in better performance than using a generic GCN, as
> demonstrated by our experimental results in Section 5.2.

**Moves.** The reused pipeline is credited ("Inspired by previous methods").
The innovation is one sentence with a figure. The observation is stated so a
reader accepts it at once ("We observe that …"), and the design follows from
it in an explicit step ("Since …, we can …", "Considering that …"). The
advantage is a contrast with the named alternative, and the measured result
points to its section.
**Apply it.** When a draft states an observation and then the method, check
for the sentence that turns the observation into the design. If the reader
must infer it, write it.

## 6. A counterexample: the key idea without the steps

YU's notes list this style as generally not recommended: the method is
simple, and the introduction gives insights and abstract components instead
of saying how the pipeline works, so that the method looks novel. The notes
add that the craft of this style lies in making the pipeline steps sound
novel, not the insight (**把pipeline步骤讲得新奇**). The aim should be to
explain in the introduction how the core contribution actually works.

The example in the notes, a 3D GAN training method, runs in five steps.

The contribution:

> To tackle this problem, we propose a novel 3D GAN training method to
> generate photo-realistic images irrespective of the viewing angle.

The key idea:

> Our key idea is as follows. To ease the challenging problem of learning
> photorealistic and multi-view consistent image synthesis, we cast the
> problem into two subproblems, each of which can be solved more easily.

Why the key idea works, without the pipeline:

> Specifically, we formulate the problem as a combination of two simple
> discrimination problems, one of which learns to discriminate whether a
> synthesized image looks real or not, and the other learns to discriminate
> whether a synthesized image agrees with the camera pose. Unlike the
> formulations of the previous methods, which try to learn the real image
> distribution for each pose, or to learn pose estimation, our subproblems are
> much easier as each of them is analogous to a basic binary classification
> problem.

A module introduced through new names (the notes: 这段话没讲清楚具体怎么做的):

> Based on this key idea, we propose a dual-branched discriminator, which has
> two branches for learning photorealism and pose consistency, respectively.
> As these branches are supervised explicitly for their respective purposes,
> high-quality images with pose consistency can be produced at each viewing
> angle, and consequently, the generator creates high-quality images and
> shapes.

A second contribution, again without the steps (the notes: 这段话没讲清楚具体怎么做的),
followed by why it works:

> In addition, we propose a pose-matching loss to give supervision to the
> discriminator for the pose consistency, by considering a positive pose (i.e.,
> rendering pose or ground truth pose) and a negative pose (i.e., irrelevant
> pose) for a given image.
>
> For example, the frontal viewpoint is one of the irrelevant poses for a
> side-view image. As reported in the experiments, this loss helps improve
> image and shape quality. This can be interpreted as a simplification of a
> classification problem from a large number of classes into binary, which is
> composed of positive and negative pairs.

**Why it is weak.** The key idea and the reason it works are clear, but the
reader learns component names and claimed effects, not what each branch
receives, what it outputs or how the loss is computed. The novelty rests on
the names.
**Apply it.** In a review, flag any sentence that names a module without its
input, operation and output, and ask for the concrete step. Keep the parts
this example does well (a stated key idea, a reason it works) and add the
steps it leaves out.
