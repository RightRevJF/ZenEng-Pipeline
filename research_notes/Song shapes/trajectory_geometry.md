# The geometry of song shapes: shape spaces for multichannel trajectories, and how to test them

Scope: the mathematics of "shape" for a song represented as a path x(t) in the six-channel palette space (intensity, anticipation, consonance, register, density, surprise; see `reports/neurochemical_palette/1_palette.md`), which shape geometries exist, what has been tried on music, how to test for real shape structure without the clustering artefact, and a concrete recommendation. The 15 Nov report (`reports/Shapes of music like story arcs.md`) already covers the story-arc literature, Cornelissen et al.'s non-clustering of melodic contour, the "PCs of smooth data are cosines" artefact, the hymn and pop datasets and the power analysis. None of that is repeated here except by reference.

Labels: **MEASURED** (a study reports data), **THEORY ONLY** (a published model or theorem states it), **OUR INFERENCE** (derivation or demonstration made here). Reading route: every web source was read through a summarising fetch tool, never line by line. Where only an abstract or a search-result record was seen, the citation says so. Licences were read from PyPI or CRAN metadata on 2026-11-28. No TheSession.org data, no figure from the project's withdrawn studies, no large download. Nothing here asks Jason to judge music by listening to rendered audio.

All demonstration code is in `/home/claude/shape_sims/geometry/` (outside the repository), with a README giving the rerun commands; outputs are saved beside the scripts as `demo*_output.txt`.

## 1. Which shape spaces exist for curves and multichannel paths, and what does each quotient out?

### Takeaway
A song's shape can be made rigorous in three complementary geometries: an **elastic (square-root velocity) geometry** that splits each trajectory into an amplitude shape and a timing (phase) warp, each with its own Riemannian distance; a **path-signature geometry** whose low-order iterated integrals give interpretable, fixed-length coordinates (net change per channel, and signed areas that measure which channel moves first); and simple **path descriptors** (arc length, tortuosity, turning). Plain L2 and dynamic time warping are the baselines to avoid as the primary geometry. Topological (persistent-homology) descriptors are not suited to whole-song shape at the sample sizes in hand.

### Cited findings
**Amplitude and phase (functional data analysis).**
- Observed curves are modelled as y_i = x_i ∘ h_i⁻¹, where x_i carries amplitude and the warp h_i carries phase. Phase variation is "incorporated within equivalence classes" of curves that differ only by warping [THEORY ONLY] ([Marron, Ramsay, Sangalli & Srivastava 2015, Statistical Science, read via summarising tool](https://re.public.polimi.it/retrieve/handle/11311/971939/75723/2015_Marron-Ramsay-Sangalli-Srivastava_StatSci.pdf)).
- The same paper says "the distinction between phase and amplitude variation is generally not univocal". What counts as phase depends on the scientific model [THEORY ONLY] ([same](https://re.public.polimi.it/retrieve/handle/11311/971939/75723/2015_Marron-Ramsay-Sangalli-Srivastava_StatSci.pdf)).
- Phase can be a nuisance to remove, or it can "contain all of the interesting information", or both amplitude and phase "can be central issues in the analysis" [THEORY ONLY] ([same](https://re.public.polimi.it/retrieve/handle/11311/971939/75723/2015_Marron-Ramsay-Sangalli-Srivastava_StatSci.pdf)).
- **Why naive registration fails.** Minimising L2 distance over warps lets one curve be squeezed into the other ("pinching"). In the paper's Gaussian example, the L2 norm fell from 0.500 to 0.024 through "a spike that nearly eliminates the area under the registered curve". The L2 registration quantity "is not symmetric and does not satisfy the triangle inequality". Smooth, constrained warps mitigate the problem [THEORY ONLY, with a worked example] ([same](https://re.public.polimi.it/retrieve/handle/11311/971939/75723/2015_Marron-Ramsay-Sangalli-Srivastava_StatSci.pdf)).

**The square-root velocity framework (SRVF) and the Fisher–Rao metric.**
- The SRVF is q = sgn(Dx)·√|Dx|. In R^d it is q = ẋ/√‖ẋ‖. It is one-to-one up to translation [THEORY ONLY] ([same](https://re.public.polimi.it/retrieve/handle/11311/971939/75723/2015_Marron-Ramsay-Sangalli-Srivastava_StatSci.pdf)).
- "The Fisher–Rao distance between any two functions is given by the L2 distance between their SRVFs." The metric is invariant to identical warping of both arguments, d(x1∘h, x2∘h) = d(x1, x2). That invariance is what removes the pinching problem [THEORY ONLY] ([same](https://re.public.polimi.it/retrieve/handle/11311/971939/75723/2015_Marron-Ramsay-Sangalli-Srivastava_StatSci.pdf)).
- The template (mean shape) is a **Karcher (Fréchet) mean** of the equivalence classes under the Fisher–Rao distance. It is centred so that the average warp relative to it is the identity [THEORY ONLY] ([same](https://re.public.polimi.it/retrieve/handle/11311/971939/75723/2015_Marron-Ramsay-Sangalli-Srivastava_StatSci.pdf)).
- `fdasrsf` 2.7.5, a Python implementation, is BSD-3-Clause on PyPI, which allows machine processing ([PyPI](https://pypi.org/project/fdasrsf/)). Its installed API includes `fdawarp` (alignment and Karcher mean), `fdahpca`, `fdavpca` and `fdajpca` (horizontal, vertical and joint amplitude-phase PCA), `elastic_distance`, `curve_functions.elastic_distance_curve`, `elastic_regression` and `elastic_logistic` [OUR INFERENCE: read from the installed package]. Its multichannel `elastic_distance_curve` defaults to `rotation=True` and normalises curves to unit length. Its phase distance is computed as arccos⟨√γ̇, 1⟩, the angle on the unit sphere of √γ̇ [OUR INFERENCE: read from the package source].

**Dynamic time warping.**
- On the UCR benchmarks, 1-NN accuracy peaked at **small Sakoe–Chiba windows** (best window 1 to 10% of length: Face 3%, Gun 3%, Trace 1%, Leaf 10%). The authors describe the common 10% band as too large and found no dataset needing unconstrained warping: "a little warping is a good thing, but too much warping is a bad thing". Reinterpolating series to equal length caused no significant accuracy loss. All data were z-normalised [MEASURED] ([Ratanamahatana & Keogh, "Three myths about DTW", read via summarising tool](https://www.cs.ucr.edu/~eamonn/DTW_myths.pdf)).

**Path signatures (rough path theory).**
- The signature of a path is the sequence of its iterated integrals. Level 1 is the increment. The signature "is invariant under reparameterisation of the path". It "determines this path in an essentially unique way". The time augmentation adds a monotone time channel, and the lead–lag augmentation doubles the channels into "future" and "past" copies. The truncated signature of a d-channel path at depth n has 1 + d + … + dⁿ components, independent of the number of samples (for example, 13 for 3 channels at depth 2). The log-signature carries the same information more compactly. "The signature transform is a kernel" [THEORY ONLY] ([Lyons & McLeod 2022, "Signature Methods in Machine Learning", first 100k of 400k characters read via summarising tool](https://arxiv.org/pdf/2206.14674)).
- Licences, from PyPI: `iisignature` 0.24 is MIT ([PyPI](https://pypi.org/project/iisignature/)); `esig` 1.0.0 is BSD ([PyPI](https://pypi.org/project/esig/)); `roughpy` 0.3.0 is BSD-3-Clause ([PyPI](https://pypi.org/project/roughpy/)); `signatory` is Apache-2.0 ([PyPI](https://pypi.org/project/signatory/)). All allow machine processing.

**Topological data analysis of time series.**
- Perea & Harer study the sliding-window (time-delay) embedding SW_{M,τ}f with persistent homology. "Maximum persistence at the point-cloud level can be used to quantify periodicity at the signal level" (the SW1PerS method) [THEORY ONLY] ([Perea & Harer, arXiv 1307.6188, abstract page only](https://arxiv.org/abs/1307.6188v2)).
- Licences: `ripser` 0.6.15 is MIT ([PyPI](https://pypi.org/project/ripser/)); `persim` 0.4.1 is MIT ([PyPI](https://pypi.org/project/persim/)); `giotto-tda` 0.6.2 is **GNU AGPLv3** ([PyPI](https://pypi.org/project/giotto-tda/)). Its network-use copyleft matters if it were ever built into the ZenEng web app. `gudhi` 3.13.0 has no licence in its PyPI metadata (licence unconfirmed) ([PyPI](https://pypi.org/project/gudhi/)).

**Other software checked.** `scikit-fda` is BSD-3 ([PyPI](https://pypi.org/project/scikit-fda/)). `tslearn` (DTW and soft-DTW) is BSD-2 ([PyPI](https://pypi.org/project/tslearn/)). `diptest` 0.12.0 is GPLv2+ ([PyPI](https://pypi.org/project/diptest/)). `umap-learn` is BSD ([PyPI](https://pypi.org/project/umap-learn/)). `music21` 10.5.2 is BSD-3 ([PyPI](https://pypi.org/project/music21/)). All are OSI licences that allow machine processing. The two GPL packages impose obligations only if redistributed inside a product [OUR INFERENCE].

### Inferences
- **Jason's "Hilbert space" and "non-Euclidean" intuitions have exact counterparts** [OUR INFERENCE, assembled from the THEORY above and the fdasrsf source]. Each song's SRVF q is a point of the Hilbert space L²([0,1], R⁶). The *shape* of a song is an orbit {(q∘γ)√γ̇ : γ a warp}, so shape space is the quotient L²/Γ. That is a metric space but not a vector space: averages must be Karcher means, not arithmetic means. The timing part, √γ̇, lies on the positive orthant of the unit sphere in L², which is a curved (non-Euclidean) Riemannian manifold. Phase distance is the angle arccos⟨√γ̇, 1⟩. Phase statistics are done in the tangent space at the identity through the shooting vector v = θ/sin θ·(ψ − cos θ), where ψ = √γ̇ and θ = arccos⟨ψ, 1⟩ (implemented in `common.warp_tangent`). So "the shape of a song" can be defined precisely as **(amplitude orbit, timing warp)**: a point in a quotient of a Hilbert space plus a point on a Hilbert sphere.
- **For palette paths, three quotients that planar-shape analysis uses would be wrong.** (i) No **rotation** quotient: rotating palette space mixes intensity with consonance, which has no musical meaning. So fdasrsf's curve default `rotation=True` must be switched off, as `common.elastic_pair` does. (ii) Probably no **scale** quotient: how far a song travels in palette space is musical information, so it should be kept as a separate variable rather than normalised away. (iii) A **common** warp across all six channels: one song has one clock, so channels should not be warped independently. Kendall's landmark shape space, which quotients translation, rotation and scale, therefore fits palette paths less well than elastic analysis with only the warp quotient.
- **DTW is L2 registration without the fix.** DTW minimises a pointwise L2-type cost over warps, which is the procedure Marron et al. show pinches, and it is asymmetric and non-metric in the same way. A tight band (Keogh's 1 to 10%) limits the damage. For averaging, clustering tests and inference, the SRVF/Fisher–Rao distance is the principled replacement, because warping acts on SRVFs by isometries [OUR INFERENCE].
- **The signature gives a choice between timing-sensitive and timing-invariant descriptions.** Without the time channel, the signature is reparametrisation-invariant. It describes the order and geometry of the movement through palette space, ignoring when it happens, so it is the signature analogue of the elastic quotient. With the time channel, it also encodes when [OUR INFERENCE from the invariance theorem]. The antisymmetric part of level 2 is the **Lévy area** A_ij = ½∫(x_i dx_j − x_j dx_i). It is positive when channel i tends to move before channel j: for (cos, sin) around a circle, A = +π. For Luthier, A(anticipation, intensity) > 0 is the geometric statement "the build leads the arrival" [OUR INFERENCE].
- **The expected Lévy area is a second-order quantity.** For a stationary process it is fixed by the antisymmetric part of the cross-covariance (the quadrature spectrum). Joint-phase surrogates that preserve cross-spectra therefore preserve it, and only channel-independent surrogates test it [OUR INFERENCE, a derivation, confirmed numerically in section 4].
- **Kernel methods.** Gaussian kernels built on elastic or DTW distances are not guaranteed positive-definite. The signature kernel is a genuine kernel (Lyons & McLeod above), so a kernel regression or a kernel two-sample test of "shape" should use the signature kernel, or Euclidean kernels on elastic tangent coordinates [OUR INFERENCE].

### Gaps
- Srivastava & Klassen's book *Functional and Shape Data Analysis* (Springer 2016) was not opened. The SRVF facts above come from the 2015 Statistical Science paper that Srivastava co-wrote. The theorem that the warp group under Fisher–Rao maps onto the positive orthant of the Hilbert sphere is taken from the fdasrsf source (which computes phase distance that way) and has not been checked against a primary text.
- No source on Kendall shape space was fetched in this pass. The statement that it quotients translation, rotation and scale of landmark configurations is standard background, to be verified before it is cited.
- The signature-kernel section of Lyons & McLeod (section 8) and its universality theorem (section 3) fell outside the part read.
- Ramsay & Silverman's *Functional Data Analysis* was not opened. Classical FDA (basis smoothing, functional PCA, landmark and continuous registration) is cited here only through Marron et al. 2015.

## 2. Which of these geometries have been applied to music, and with what results?

### Takeaway
Hardly any. The one music TDA paper found (Bergomi & Baratè 2020) is qualitative, with no accuracy figures. No published use of elastic SRVF analysis or of path signatures on melody, tension or palette curves was found. The closest quantitative work on continuous tension curves uses windowed trend models, not shape spaces. For Luthier, a rigorous song-shape geometry would therefore be new work, not a replication.

### Cited findings
- **TDA of music (Bergomi & Baratè 2020, *Journal of Mathematics and Music*).** Symbolic MIDI input. Pitch classes sit on a toroidal Tonnetz, and each vertex's height grows with the summed duration of its notes over windows of w bars (2, 4 or 8). A lower-level-set filtration gives 0-dimensional persistence diagrams, which are compared by bottleneck distance and aligned across time by DTW. Small classical, pop and jazz sets were grouped by style. **No accuracy, precision or baseline is reported**, so the evaluation is descriptive. Example: Schoenberg pieces are far from the tonal works, and versions of one jazz standard separate from another at 4-bar windows [MEASURED, qualitative] ([Bergomi & Baratè 2020, PDF read via summarising tool](https://math-musique.pages.math.unistra.fr/bibliothèque/2020%20-%20BERGOMI%20-%20Homological%20persistence%20in%20time%20series,%20an%20application%20to%20music%20classification.pdf)). The representation is a harmony-content time series, not a melodic or tension trajectory.
- **Continuous tension curves.** Farbood & Upham modelled listeners' continuous tension ratings of performances with a trend-salience model that has separate attention and memory windows for each feature. They report optimal windows of about 20.5 to 22 s for harmony (the paper's own figures disagree slightly), about 4 s for pitch height and about 2 s for onset frequency, tempo and dynamics. The model correlated with mean tension at ρ = 0.86 on training data and 0.79 on held-out data. The paper does **not** use functional data analysis [MEASURED] ([Farbood & Upham 2013, Frontiers in Psychology, read via summarising tool](https://pmc.ncbi.nlm.nih.gov/articles/PMC3874841)).
- **Symbolic-music classification literature.** Two checked candidates turned out not to use signatures: a 2023 systematic comparison of piano-roll, sequence and graph representations ([Zhang et al. 2023, abstract page](https://arxiv.org/abs/2309.02567)) and an ISMIR 2022 study of jSymbolic feature-group stability ([Vatolkin & McKay 2022, read via summarising tool](https://archives.ismir.net/ismir2022/paper/000056.pdf)).
- **Signature methods review.** The applications listed in the part read are speech emotion recognition, health, human action recognition and anomaly detection. Music is not mentioned there ([Lyons & McLeod 2022, partial read](https://arxiv.org/pdf/2206.14674)).

### Inferences
- The Farbood & Upham windows give a principled **smoothing scale** for palette channels before shape analysis: about 2 to 4 s for the surface channels (density, register, intensity) and about 20 s for harmony or consonance. In a 32-bin hymn stanza of about 40 s, each bin is about 1.25 s, so consonance needs smoothing over roughly 15 bins while density needs almost none. Channel-specific smoothing should precede SRVF differentiation, because the SRVF uses the derivative and amplifies noise [OUR INFERENCE].
- Bergomi & Baratè's pipeline shows a TDA descriptor travelling through time. It gives no evidence that topological features capture the whole-song shape that listeners track [OUR INFERENCE].

### Gaps
- **Elastic analysis of performance tempo curves.** A search surfaced a bibliographic record for Almansa & Delicado (2009, *Connection Science*) on functional data analysis of Schumann's *Träumerei* tempo curves. The dblp page was blocked, so its content and results were not read. Whether any published study applies SRVF elastic registration to performance tempo curves was not established.
- **Vines, Nuzzo & Levitin's FDA work** on continuous tension and performance ratings (Music Perception, mid-2000s) was not reached. The search returned other papers.
- **Path signatures for music.** Two searches found no paper applying signatures to melody, harmony, tension or performance trajectories. That is "not found", not "does not exist".
- The Cornelissen et al. contour papers are covered in the 15 Nov report and are not re-cited here.

## 3. How can one test for real shape structure, and test shape against an outcome, without the clustering artefact?

### Takeaway
Two questions need separate nulls. "Is there a shared shape?" is tested by per-song surrogates that destroy alignment to the song's start and end but keep each song's spectrum and values. "Are there discrete types?" is tested by an unimodal null with the data's mean, covariance and marginals: a Gaussian or Gaussian-copula parametric bootstrap, as in SigClust, generated in raw path space and then sent through exactly the same pipeline. Outcome tests use continuous shape coordinates, cross-validation and permutation, and report the increment over level and controls.

### Cited findings
- **Clusterability methods compared.** Adolfsson, Ackerman & Brownstein compared dip and Silverman tests on pairwise distances, on the first principal component and on a principal curve, plus the classic versions and the Hopkins statistic. Their conclusion: "the methods with the most reasonable results include distance dip, distance Silverman, PCA dip, and PCA Silverman". Principal-curve methods had inflated Type I error. Dip-based methods were robust to outliers, while Silverman and Hopkins treat outliers as small clusters. On chaining structures (lines, circles), **dist-dip was the only method that kept Type I error controlled while keeping good power**. Distance-based methods were "overly conservative in some settings". Dip tests ran in under 0.01 s each [MEASURED, simulation study] ([Adolfsson et al. 2019, Pattern Recognition; arXiv full text read via summarising tool](https://arxiv.org/pdf/1808.08317.pdf)).
- **SigClust.** The null hypothesis is that the data come from a single Gaussian. The test statistic is the 2-means cluster index (within-cluster over total sum of squares), and null distributions are simulated from a Gaussian fitted to the data. The method is applied repeatedly for more than two clusters. Source: Liu, Hayes, Nobel & Marron (2008), JASA 103(483): 1281–1293. The R package `sigclust` is GPL-2 | GPL-3 [THEORY ONLY plus software] ([CRAN reference manual](https://cran.r-project.org/web/packages/sigclust/refman/sigclust.html)).
- **Multichannel surrogates.** The same random phase is added to every channel at each frequency. That preserves each channel's linear autocorrelation and all linear cross-correlations, because the cross-spectrum depends only on phase differences. The preserved autocorrelation is the *circular* one. The authors note that the pseudocode in an earlier paper was incorrect [THEORY ONLY] ([Prichard & Theiler 1994, arXiv, read via summarising tool](https://arxiv.org/pdf/comp-gas/9405002)).
- **IAAFT.** The iterative scheme alternates between imposing the data's Fourier amplitudes and rank-reordering to restore the data's values, because "the first step enforces the correct spectrum but usually the distribution will be modified". It tests the null of a Gaussian linear process seen through a monotone measurement function. Its worked example uses **19 surrogates for a one-sided test at 95%**, and the authors recommend one-sided tests. They warn that a rejection does not by itself prove nonlinear dynamics [THEORY ONLY] ([Schreiber & Schmitz 1996, PRL 77:635; arXiv preprint read via summarising tool](https://arxiv.org/pdf/chao-dyn/9909041)).

### Inferences
- **Question 1, "is there a shared shape?"** Statistic: R = ‖mean path‖² / mean ‖path‖², computed on level-removed paths. Nulls, generated per song: (i) a random circular time shift applied to all channels at once (keeps everything except position in the song), (ii) joint-phase IAAFT (keeps spectra, cross-spectra and values), and (iii) a smooth-GP or AR(1) surrogate. In section 4, AR(1) turns out to be a poor null for smooth curves because it is rougher than they are [OUR INFERENCE].
- **Question 2, "are there types?"** Use a parametric bootstrap from a single Gaussian, or from a Gaussian copula with the data's exact marginals, **fitted in raw path space and passed through the same normalisation, warping and feature map as the data**. Statistics: dist-dip, cluster index, best silhouette, and bootstrap stability, each compared with its value under the null rather than with a fixed threshold. Planted-cluster positive controls must include timing jitter. Each failure mode behind these rules is demonstrated in section 4 [OUR INFERENCE].
- **Outcome tests without clustering.** Use continuous coordinates: elastic amplitude tangent-PCA scores, phase PCA scores, low-order signature or log-signature terms, and Lévy areas. Fit a cross-validated model and get the null by permuting the outcome (199 to 999 permutations). Report the **increment** over a level-only and controls-only model. Include a shuffled-label negative control, and compare against cluster dummies. This is the Toubia-style continuous approach recommended in the 15 Nov report, made specific to elastic and signature coordinates [OUR INFERENCE].

### Gaps
- Tibshirani's gap statistic and Cornelissen et al.'s dist-dip-on-UMAP variant were not re-read in this pass. The gap statistic's uniform reference distribution is a weaker null than a covariance-matched Gaussian for smooth curves (an inference, not checked against the paper).
- No literature was found on clusterability testing in elastic (quotient) shape spaces as such. The calibration evidence below comes from the demonstrations alone.

## 4. What do the demonstrations show? (synthetic curves and 120 Bach chorales)

### Takeaway
On structureless smooth curves, k-means always returns the four classic shapes, while correctly calibrated tests find no clusters. Pure timing variation creates spurious "early-peak and late-peak types" under L2, and elastic analysis resolves it into one shape plus a continuous timing coordinate. With timing jitter, elastic distance recovers planted shapes perfectly (ARI 1.00 against 0.50 for L2), and the Lévy area recovers planted lead–lag types that L2 cannot see. In Bach chorales there is a strong shared shape: a register arch and a cadential close in density and consonance, about eight times the surrogate level. Every apparent sign of discrete types turned out to be an artefact of calibration, outliers or anisotropy. Every number in this section is **OUR INFERENCE** (a demonstration).

### Cited findings
- The music in demo 3 is J. S. Bach's four-part chorales from the music21 corpus. Bach's music is public domain. music21 itself is BSD-3 ([PyPI](https://pypi.org/project/music21/)). The licence of the corpus encodings as separate files is unconfirmed.

### Inferences
**Demo 1: one-channel curves** (`demo1_curves.py`; 300 Gaussian-process curves, length-scale 0.2, M = 50, centred and unit-normalised).
- k-means with k = 4 gave a U centroid (correlation with cos 2πt +0.88), an arch (−0.83), a descending centroid (corr with cos πt +0.94) and an ascending one (−0.84). The first three principal components matched cosines at |r| = 0.98, 0.99 and 0.99, carrying 42%, 31% and 16% of variance. This reproduces, on the project's own code, the artefact described in the 15 Nov report.
- **Calibration pitfall.** A Gaussian null fitted to the *already normalised* curves flagged clusters (cluster-index p = 0.01, silhouette p = 0.01). The reason is that unit normalisation puts curves on a sphere shell, which is lighter-tailed than a Gaussian. Fitting the Gaussian to the raw curves and normalising each simulated set the same way gave p = 0.43, 0.47 and 0.68 (dip), so no clusters. **The null must pass through the same pipeline as the data.**
- **Phase masquerading as type.** For 120 copies of one late-peak bump under random warps, L2 2-means split them into "types" with mean peak positions 0.48 and 0.79, and dist-dip on L2 distances gave p = 0.032, a false positive. On elastic amplitude distances, dist-dip gave p = 0.997. Alignment shrank the SRVF spread from 10.07 to 2.25, and the first phase principal component correlated |r| = 0.98 with the true warp parameter. One shape, with timing as a continuous coordinate.
- **Positive control with timing jitter.** Three planted shapes (late peak, two peaks, ramp with a dip), random warps and noise, N = 120. ARI was 0.50 for L2 k-means, 0.52 for L2 average linkage and **1.00 for elastic average linkage**. Dist-dip p was 0.99 on L2 distances and below 0.0001 on elastic distances.
- **Type I error.** Over 20 null replicates (N = 60), dist-dip rejected at p < .05 in **0 of 20** for elastic distances and 0 of 20 for L2. The median p was 0.99. The test is conservative, as Adolfsson et al. found, so power must be checked with planted controls at the real sample size.
- **Cost.** Elastic distance (fdasrsf dynamic programming, both directions) took 17.9 ms per pair at M = 50, one channel.

**Demo 2: six-channel synthetic palette paths** (`demo2_palette_paths.py`).
- Null: six channels mixed from three smooth latent processes, N = 200. k-means returned four groups in both flattened-L2 and signature space. Level-3 signature "types" were lopsided (sizes 4, 10, 17 and 169) because high-level signature terms are heavy-tailed. The Gaussian path-space null found no clusters: L2 coordinates gave p = 0.80, 0.64 and 0.58; signature coordinates gave 0.22, 0.42 and 0.10.
- **Planted lead–lag types under random warps** (N = 160). Two types had identical channel bumps, but anticipation peaked 0.15 *before* intensity in one type and 0.15 *after* it in the other. ARI was 0.10 for flattened L2 k-means and 0.20 for level-2 signature k-means. Splitting by the sign of the Lévy area A(intensity, anticipation) gave **1.00**, and that area classified the type with AUC 1.00. Mean areas were −1.70 and +1.68. Dist-dip p was 0.97 on L2 and below 0.0001 on the vector of 15 Lévy areas. The level-2 signature carries the information, but unweighted k-means on all 56 terms dilutes it.
- **Cost.** A level-3 signature with 7 channels including time, at M = 48, took about 0.05 to 0.09 ms per song.

**Demo 3: 120 Bach chorales** (`demo3_chorales.py`, `demo3b_signature_null.py`, `demo3c_stability.py`). Proxy channels: soprano register, onsets per beat across all parts, and soprano–bass consonance. Each chorale is binned to 32 slices. 64 chorales are minor and 56 major (music21 key analysis).
- **Shared shape is real.** R = 0.082 against median surrogate R of 0.008 to 0.010 (95th percentiles 0.011 to 0.012) for circular-shift, joint-IAAFT and AR(1) surrogates. p = 0.005 for each, the floor with 199 surrogates. The mean shape: register starts low (−0.48 z), peaks mid-stanza (+0.26) and falls to −0.77 by the end, an arch. Density stays level and then drops to −1.54 z in the final bin (the closing long chord). Consonance rises to +0.57 z at the end (the cadence).
- **No types in L2 or elastic space.** L2 shape coordinates gave cluster-index p = 0.89, silhouette p = 0.70 and dip p = 0.69 against the Gaussian null, and 0.60, 0.40 and 0.68 against the copula null. Dist-dip on elastic amplitude distances gave p = 0.958, and on phase distances p = 0.995. The elastic matrix took 97 s for 7,140 pairs (13.6 ms per pair, d = 3, M = 32).
- **Apparent signature-space types are outlier-driven.** Level-3 signature coordinates looked clusterable against the Gaussian null (cluster index p = 0.03, dip p = 0.01) and still marginally against the copula null (dip p = 0.05). After dropping the 5% of songs with the largest signature norm, the dip p rose to 0.82. The top five songs carried 19% of the total squared norm. Level 2 was mixed after the outlier drop: cluster index p = 0.01, silhouette p = 0.06, dip p = 0.39. Under a rule requiring every statistic to beat every null, that is "no types".
- **Bootstrap stability is not evidence of clusters.** The k = 2 split in elastic-MDS space was stable (median ARI 0.78), above the 0.6 design threshold of the 15 Nov report. A structureless Gaussian with the same covariance was **exactly as stable (0.78)**, because anisotropic unimodal data split stably along their long axis. Stability must be compared with its value under the null. The signature level-2 split (0.90 against a null of 0.66) is consistent with the heavy tails shown above.
- **Prediction procedure.** The stand-in outcome was minor against major mode, chosen to exercise the procedure, not because it is interesting. Cross-validated AUCs with permutation p (199 permutations): level only 0.51 (p = 0.44); L2 shape PCs 0.56 (0.17); elastic amplitude MDS 0.55 (0.27); elastic phase MDS 0.55 (0.18); level-2 signature 0.51 (0.45); level plus amplitude plus phase 0.54 (0.30); **k-means cluster dummies 0.42 (0.76)**; shuffled-label control 0.55. Nothing predicts mode. The control shows that AUC about 0.55 is noise at N = 120, and the cluster dummies did worst.
- **Lead–lag in chorales.** Mean Lévy areas were A(register, density) +1.56, A(register, consonance) −0.86 and A(density, consonance) +1.12. All differ from channel-independent IAAFT surrogates (p = 0.01 to 0.02). Against joint-phase surrogates, which keep cross-spectra, p = 0.04, 0.10 and 0.09. Against circular shifts, p = 0.24 to 1.00. This confirms that the expected Lévy area is a cross-spectral property: channel-independent surrogates test whether coupling exists, and joint surrogates test whether anything beyond linear coupling exists. A positive A(register, density) is consistent with the cadence: the melody descends before the final long chord thins the onsets.

**Demo 4: sliding-window persistence** (`demo4_sliding_window_tda.py`; window equal to one cycle).
- The maximum H1 persistence was 1.19 for songs with three verse–chorus cycles and 1.15 for smooth random curves with a 0.08 length-scale. Both beat their AR(1) surrogates (in 100% and 97% of songs) because AR(1) surrogates are rougher than smooth curves. With a length-scale of 0.20 the score fell to 0.95 (57% above surrogate). On chorale density at 32 bins, there was no phrase periodicity beyond AR(1) (0.34 against 0.35; 45% above). **The score measures oscillation, not repetition of material, and AR(1) is a miscalibrated null for smooth palette channels.** For verse–chorus recurrence, self-similarity matrices of the score are the better tool.

### Gaps
- The demonstrations use three proxy channels, not Luthier's six palette scorers, and one stand-in label. They show that the procedure works and fails in the expected places. They say nothing about hymn adoption, charts or liking.
- Statistical power of the elastic dist-dip test at the project's real sample sizes (134 to 272 tunes) under realistic timing jitter was not mapped. Only one planted-cluster configuration was run.
- The elasticity penalty λ was 0 throughout. Sensitivity to λ and to warp constraints (Marron et al.'s smooth-warp mitigation) is untested here.

## 5. Recommendation: geometry, null test and testable ideas

### Takeaway
Define a song's shape as **(level, elastic amplitude shape, timing warp, low-order signature)** on its six-channel palette path. Test "shared shape" with per-song surrogates and "types" with a pipeline-matched Gaussian or copula null. Predict outcomes only from continuous coordinates, with permutation tests and the increment over level and controls.

### Cited findings
- The SRVF/Fisher–Rao facts, warp-invariance and Karcher mean are from [Marron et al. 2015](https://re.public.polimi.it/retrieve/handle/11311/971939/75723/2015_Marron-Ramsay-Sangalli-Srivastava_StatSci.pdf) [THEORY ONLY].
- Signature invariance, augmentations and dimensions are from [Lyons & McLeod 2022](https://arxiv.org/pdf/2206.14674) [THEORY ONLY].
- dist-dip behaviour is from [Adolfsson et al. 2019](https://arxiv.org/pdf/1808.08317.pdf) [MEASURED, simulation].
- The single-Gaussian null is from [SigClust](https://cran.r-project.org/web/packages/sigclust/refman/sigclust.html) [THEORY ONLY].
- Joint-phase surrogates are from [Prichard & Theiler 1994](https://arxiv.org/pdf/comp-gas/9405002) [THEORY ONLY].
- IAAFT and the 19-surrogate one-sided test are from [Schreiber & Schmitz 1996](https://arxiv.org/pdf/chao-dyn/9909041) [THEORY ONLY].
- Small DTW bands are from [Ratanamahatana & Keogh](https://www.cs.ucr.edu/~eamonn/DTW_myths.pdf) [MEASURED].
- Feature smoothing windows are from [Farbood & Upham 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3874841) [MEASURED].

### Gaps
- The recommendation has been tested only on synthetic data and on 120 chorales with proxy channels. It has not been run on the engine's real palette scorers or on any outcome.
- The scale question (whether to quotient path length) is a modelling choice argued here, not tested.

### Inferences

#### (a) Recommended shape geometry: formulas, parameters, software [OUR INFERENCE unless marked]

**Representation.**
- Per song, the palette path is x(t) = (intensity, anticipation, consonance, register, density, surprise)(t), with t ∈ [0, 1] normalised song time.
- Bin by **bin means**: M = 32 for one hymn stanza, M = 64 to 100 for a whole song. Never use a Fourier low-pass (15 Nov report).
- z-score each channel **across the corpus**, not per song.
- Smooth each channel before differentiating, at a channel-specific scale: about 2 to 4 s for density, register and intensity, and up to about 20 s for consonance or harmony (Farbood & Upham windows [MEASURED basis]). Use a Savitzky–Golay filter or a Gaussian kernel, and check it on ramps and steps.
- Split **level** ℓ = ∫x dt (six numbers, kept as separate variables) from **shape** x̃ = x − ℓ.

**Layer 1: elastic amplitude and phase (the main geometry).**
- SRVF: q(t) = x̃′(t)/√‖x̃′(t)‖ (q = 0 where x̃′ = 0).
- Warps act as (q, γ) ↦ (q∘γ)√γ̇, with **one warp for all six channels**.
- Amplitude distance: d_a(x₁, x₂) = min_γ ‖q₁ − (q₂∘γ)√γ̇‖_{L²}. Compute it by dynamic programming in both directions and take the minimum. Phase distance: d_p = arccos ∫₀¹ √γ̇* dt for the optimal γ*.
- No rotation quotient. No scale quotient by default: keep the SRVF norm ‖q‖² = path length as a variable.
- Mean shape: the Karcher mean μ = argmin_μ Σᵢ d_a(μ, xᵢ)², computed by alternating alignment to μ and averaging aligned SRVFs, 4 to 10 iterations.
- **Amplitude coordinates**: PCA of the aligned SRVFs (tangent coordinates at μ), keeping 3 to 5 components.
- **Phase coordinates**: PCA of the shooting vectors v = θ/sin θ·(√γ̇ − cos θ), θ = arccos⟨√γ̇, 1⟩, keeping 2 to 3 components. For musical reading, also keep γ*(0.5) (when the song's midpoint "really" happens) and the warped time of the global intensity peak.
- Elasticity penalty: start at λ = 0, then rerun with λ > 0 or band-limited warps, to make sure no result depends on extreme warps. That is the SRVF counterpart of Keogh's small-band finding.
- Software:
  - One channel: `fdasrsf.fdawarp(f, t).srsf_align()`, with `fdahpca`, `fdavpca`, `fdajpca` and `elastic_distance`.
  - Six channels: `fdasrsf.curve_functions.optimum_reparam_curve` on unnormalised SRVFs, wrapped with no rotation as in `/home/claude/shape_sims/geometry/common.py` (`elastic_pair`, `elastic_matrix`, `karcher_align`, `warp_tangent`).
  - Licence: fdasrsf is BSD-3.
- Cost (measured here): 13.6 ms per pair at d = 3, M = 32, and 17.9 ms per pair at d = 1, M = 50. A full distance matrix for N = 272 Open Hymnal tunes (about 37,000 pairs) takes roughly 8 to 10 min. For the 5,000-tune incipit set, do not build the full matrix (about 12.5 M pairs, over 40 h). Use Karcher alignment instead: N alignments per iteration, about 5,000 × 5 × 7 ms ≈ 3 min, then work with tangent coordinates.

**Layer 2: path signature at order 2 to 3 (lead–lag and ordering).**
- Path: X̂(t) = (t, x̃(t)) with a basepoint at the origin.
- Signature: S(X̂)^{i₁…i_k} = ∫_{0<t₁<…<t_k<1} dX̂^{i₁}_{t₁}…dX̂^{i_k}_{t_k}, k ≤ 3. That gives 7 + 49 = 56 terms at level 2 and 399 at level 3. Prefer the **log-signature**, which has 28 terms at level 2 for 7 channels.
- Primary interpretable terms:
  - Level 1: net change of each channel from start to end (6 terms).
  - Level 2: the **Lévy areas** A_ij = ½(S^{ij} − S^{ji}) for the 15 channel pairs, positive when channel i moves first. Key pairs are (anticipation, intensity), (density, intensity), (register, intensity) and (surprise, consonance). Also the 6 time–channel areas A(t, x_i), which say whether channel i's movement falls early or late.
- Compute the same signature **without** the time channel to get the timing-free ordering of the movement (the signature counterpart of elastic amplitude).
- Scale robustly (rank or log-modulus) before any distance computation, because level-3 terms are heavy-tailed (demos 2 and 3).
- Software: `iisignature.sig` and `logsig` (MIT), `roughpy` or `esig` (BSD). Cost: about 0.05 to 0.09 ms per song.

**Layer 3: plain descriptors.**
- Arc length L = ∫‖x̃′‖ dt.
- Directness = ‖x(1) − x(0)‖ / L (tortuosity is the inverse).
- Total turning = Σ angles between successive velocity vectors.
- Peak position and peak height of intensity.
- These come from `common.path_descriptors`. They duplicate parts of layers 1 and 2 but are easy to explain.

**Not recommended as the primary geometry.**
- Flattened L2 or Pearson-correlation shape fit, which confuses timing with shape (demo 1).
- Unconstrained DTW, for the pinching, non-metric and asymmetry reasons in section 1. A tight-band DTW (≤ 10%) is acceptable only as a robustness check.
- Kendall shape space, because of its rotation and scale quotients.
- Sliding-window persistence as a shape descriptor (demo 4). `ripser` (MIT) stays available for periodicity questions. Avoid `giotto-tda` (AGPLv3) in anything served by the web app.
- For Luthier's judge (palette report, "shape fit" rule): replace the trajectory correlation with fit = exp(−d_a(song, template)²/s_a²) · exp(−d_p²/s_p²). That scores the planned *shape* and the planned *timing* separately, so a chorus two bars late is penalised as a timing error, not as a different shape.

#### (b) Null-model test procedure [OUR INFERENCE; components cited above]

1. **Pre-register** the channels, M, smoothing scales, λ, the number of coordinates and the outcome model before seeing outcomes.
2. **Instrument checks.** Run the smoothers on synthetic ramps and steps (no invented humps). Run planted-type positive controls **with timing jitter** at the real N. The elastic pipeline must recover them (demo 1c: ARI 1.00). Run phase-only negative controls: the pipeline must not call timing differences "types" (demo 1b).
3. **Question 1, shared shape.** Compute R = ‖mean x̃‖²/mean‖x̃‖². Also compute the Karcher-mean amplitude strength (the same ratio on aligned SRVFs). Compare each with 199 surrogate corpora of each family:
   - (i) a per-song circular shift common to all channels;
   - (ii) per-song joint-phase IAAFT (Prichard–Theiler phases plus Schreiber–Schmitz rank adjustment);
   - (iii) a smooth-GP surrogate with the song's fitted length-scale (preferred over AR(1), which is rougher than smooth channels; demo 4).

   Declare a shared shape if the data exceed the 95th percentile of every family (one-sided). Report the mean path and the bins where it departs from the surrogate band.
4. **Question 2, types.** Simulate 99 to 199 datasets from a single Gaussian **and** from a Gaussian copula with the data's exact marginals, both fitted in raw binned path space. Push each through the identical pipeline: level removal, SRVF, alignment, signature, scaling.

   Statistics:
   - dist-dip on elastic amplitude distances, on phase distances and on signature distances;
   - the 2-means cluster index (SigClust);
   - the best silhouette for k = 2 to 6;
   - bootstrap ARI stability.

   Each statistic is compared with its own null distribution, never with a fixed threshold (demo 3c: null stability was 0.78). Rerun after removing the 5% largest-norm songs (demo 3b). Declare types **only if every statistic beats both nulls, survives outlier removal, and the clusters replicate in a held-out half or a second corpus**. Otherwise report continuous coordinates. The decision rule from the 15 Nov report stands, with these calibration corrections.
5. **Question 3, outcomes.** The predictors are the level (6), amplitude PCs (3 to 5), phase PCs (2 to 3), selected Lévy areas and log-signature level-2 terms, plus controls (metre, date, tradition, length for hymns; year, artist for songs).
   - Models: negative binomial for Hymnary instances; logistic or ordinal models for other outcomes.
   - Report the cross-validated increment (ΔAUC, Δ pseudo-R² or Δ deviance) of shape over level plus controls.
   - p-value: permute the outcome within control strata, 999 permutations, refitting the whole pipeline inside each fold.
   - Add a shuffled-outcome negative control and a cluster-dummy comparison. Correct for the number of coordinate families tested (Holm).
6. **Lead–lag tests.** Test each Lévy area against channel-independent surrogates (does coupling exist?) and joint-phase surrogates (is there more than linear coupling?). Circular-shift surrogates are uninformative for areas (demo 3, Q4).

#### (c) TESTABLE IDEAS

| # | Variable | Expected direction or value | How to compute (project data or named open source) | What result would refute it | Label |
|---|---|---|---|---|---|
| G1 | Shared-shape strength R of hymn stanza paths (level removed) | R above the 95th percentile of circular-shift, joint-IAAFT and smooth-GP surrogates (chorales: 0.082 against 0.011) | Open Hymnal 272 tunes (on disk) and music21 Bach chorales, 32 bins, palette scorers; `common.shared_shape_strength`, `multichannel_surrogate` | R inside the surrogate band for any family | OUR INFERENCE (demo 3 on chorales) |
| G2 | Mean register path across a stanza | Arch: rises from the start, peaks between 0.4 and 0.6, ends lowest (chorales: −0.48 → +0.26 → −0.77 z) | Same corpora; Karcher mean of the register channel with a pointwise surrogate band | Mean path monotone, flat, or peaking outside 0.3 to 0.7 against the surrogate band | OUR INFERENCE (demo 3); phrase-level arch tendency is MEASURED in Cornelissen et al. 2021 (15 Nov report) |
| G3 | Closing signature: density in the last bin, and consonance over the last 3 bins | Density drop below −1 z, consonance above +0.3 z (chorales: −1.54 and +0.57) | Same; also Lieder (OpenScore) for a non-chorale check | No final-bin departure from surrogates in hymns or Lieder | OUR INFERENCE |
| G4 | Clusterability of elastic amplitude coordinates at stanza scale | No types: dist-dip and SigClust p > .05 against the Gaussian and copula nulls | Open Hymnal plus chorales; procedure (b) step 4 | Every statistic beats both nulls, survives outlier removal and replicates across corpora | OUR INFERENCE (demos 1 and 3); consistent with MEASURED contour non-clustering (15 Nov report) |
| G5 | Phase share: Σd_p² / (Σd_a² + Σd_p²) after normalising each distance by its null median | Larger for whole songs with variable section lengths than for single hymn stanzas | Rock Corpus (CC BY 4.0, 15 Nov report) whole songs against Open Hymnal stanzas | Phase share equal or smaller for whole songs | OUR INFERENCE (direction is a prediction, untested) |
| G6 | Lévy area A(anticipation, intensity) per song | Positive mean (the build leads the arrival), beyond channel-independent IAAFT surrogates | Luthier palette scorers run on Lakh MIDI matched songs (CC BY 4.0) or Open Hymnal; `common.levy_areas` | Mean area ≤ 0, or inside the independent-surrogate band | OUR INFERENCE (palette eq. 1 implies it; untested on data) |
| G7 | Lévy area A(register, density) in chorales and hymns | Positive (melody moves before texture thins at cadences; chorales +1.56, p = .01 against independent surrogates) | Chorales (demo 3), replicated on Open Hymnal | Sign reverses or vanishes in hymns | OUR INFERENCE |
| G8 | Elastic against L2 recovery of planted profiles under section-length jitter | ARI(elastic) > ARI(L2) (synthetic: 1.00 against 0.50) | Luthier-generated songs with 3 planted target profiles and random section lengths; cluster both ways | ARI(elastic) ≤ ARI(L2) on engine output | OUR INFERENCE (demo 1c) |
| G9 | Stability of the judge's shape fit when a chorus is moved by 2 bars | Elastic amplitude fit changes less than correlation fit; the timing change appears in d_p | Luthier candidates, perturbed versions, both fit measures | Elastic fit changes as much as or more than correlation | OUR INFERENCE |
| G10 | Incremental predictive value of continuous shape coordinates (amplitude, phase, Lévy areas) for Hymnary Total Instances | Small positive ΔDeviance (|r| ≤ ~0.1), possibly null; never larger than metre or date | 134-tune Open Hymnal × Hymnary join, then the full-list join (15 Nov report); procedure (b) step 5 | Shape coordinates add nothing (permutation p > .05) in the adequately powered set. A null at N = 134 is uninformative below r ≈ 0.24 | OUR INFERENCE |
| G11 | Continuous coordinates against cluster dummies as predictors | CV performance of continuous ≥ dummies (chorales: 0.55 against 0.42; both n.s.) | Any outcome above; same folds | Dummies significantly beat continuous coordinates | OUR INFERENCE (demo 3) |
| G12 | Apparent signature-space clusterability | Vanishes after removing the top 5% of signature norms or after rank scaling (chorales: dip p 0.01 → 0.82) | Any corpus; demo 3b | Clusterability persists after outlier removal and against the copula null | OUR INFERENCE |
| G13 | Calibration of the Gaussian null | Fitted to normalised curves: false clusters; fitted raw and passed through the pipeline: no clusters (p 0.01 against 0.43 on structureless curves) | Synthetic; demo 1a | The naive null shows no excess false positives | OUR INFERENCE |
| G14 | Sliding-window H1 persistence as a verse–chorus recurrence score | Does not separate cyclic from smooth through-composed songs beyond what spectra already show (1.19 against 1.15) | Synthetic, then Rock Corpus with section labels; compare against a self-similarity-matrix repetition score | H1 score separates labelled strophic from through-composed songs better than the self-similarity score | OUR INFERENCE (demo 4) |
| G15 | Hymn incipit contour (15 to 20 scale degrees) in elastic coordinates | Continuous, unclustered; adds at most a small amount to Total Instances beyond metre and mode | Hymnary `tunes_top5000.csv` incipit field (on disk); one-channel `fdasrsf` Karcher alignment on note index, no full distance matrix | Clear types (procedure b) or a large effect (|r| > 0.2) | OUR INFERENCE |

Rerun: `cd /home/claude/shape_sims/geometry && .venv/bin/python demo1_curves.py` and so on (see `README.md` there; demo3 must run before demo3b, demo3c and demo4).
