# Markovian Resolution Limit

**How many interventions are needed to resolve bounded microscopic dynamics behind a memoryless quantum-noise law?**

Part of **Quantum Noise under Control**, alongside [**Noise-Rate-Activated Sensing**](https://github.com/GoGoKo699/Noise-Rate-Activated-Sensing). This repository studies temporal resolution and access inside microscopic interactions; its sister studies how noise-strength selection changes attainable sensing precision.

This project proves a matching operational law for finite-dimensional dissipators with an optimally centered jump representation and no coherent Hamiltonian term in that representation. A microscopic model can retain an arbitrarily large finite environment, while the experimenter can use protected quantum memory, keep every measurement outcome, and choose contact times through classical feedback.

Let $`\nu>0`$ be the intrinsic short-time loss rate of the target, let $`\Lambda\ge\nu`$ bound the complete system-affecting microscopic interaction, and observe one run over $`T=1/\nu`$. With at most $`N`$ instantaneous interior system contacts,

```math
\boxed{
\frac1{64}\min\!\left\{1,N\frac{\nu^2}{\Lambda^2}\right\}
\le\Gamma_N\le\Delta_N
\le
\min\!\left\{1,2\cosh^2(1)N\frac{\nu^2}{\Lambda^2}\right\}.
}
```

Here $`\Delta_N`$ is the distance to the closest microscopic model, maximized over all allowed testers after fixing that model. The stronger lower guarantee $`\Gamma_N`$ uses one binary experiment, with the same decision rule, against every microscopic alternative. The [operational model](science/model.md) defines both quantities precisely.

- **Universal witness:** repeated survival projections give a positive probability gap for every bounded-strength microscopic model, without identifying its bath.
- **Uniform converse:** one finite-bath simulator, fixed independently of the tester and its contact budget, stays close to the Markov prediction for every allowed experiment. Its uninterrupted collision cells match the target channels exactly.

Thus a constant single-run distinguishing advantage has a worst-case contact cost proportional to $`(\Lambda/\nu)^2`$. The constants are universal and are not optimized.

## When coherent drift consumes part of the budget

The [noncommuting drift theorem](science/extension.md) allows a known Hamiltonian of centered norm at most Λ/2 alongside optimally centered jumps. The same quadratic contact law holds for N ≥ 1 with both the drift and simulator charged. The zero-contact identity is a separate result for the original dissipative model.

[Worked exercise](learning/MILESTONES.md) · [Finite check](verification/check_extension.py)

## Results and physical scope

| Result | Supported statement |
|---|---|
| Qubit amplitude damping | For excited-state decay rate $`\gamma`$, $`\nu=\gamma`$; the lower coefficient improves from $`1/64`$ to $`5/64`$. |
| Terminal-only observation | $`\Gamma_0=\Delta_0=0`$: an admissible microscopic construction reproduces the specified final channel exactly, including on entangled inputs. |
| Accuracy versus coupling | For $`N\ge1`$ and $`0<\eta<1/64`$, the required strength is $`\Lambda_{\min}(N,\eta)=\Theta(\nu\sqrt{N/\eta})`$. |
| Timing tolerance | A factor-two range of waiting intervals preserves the universal survival witness's scaling; accumulated instrument errors have an explicit additive bound. |

The generator condition is substantive. Shifting Lindblad jumps by scalar multiples of the identity can change the coherent Hamiltonian needed to represent the same physical dynamics. The [rate definition and counterexample](science/dissipators.md) make that restriction explicit.

The familiar Zeno scale, collision models, variance normalization and one-channel dilation costs are established ingredients. [Berk et al.](references/RELATED_WORK.md#berk2023) also establish temporal resolution as a resource; the comparison includes the subsequent correction to their process monotones. The contribution studied here is their combination into the matching **controlled-process** law, including the converse against every permitted adaptive tester. [Related work](references/RELATED_WORK.md) compares the exact assumptions with prior decoupling, reset-simulation, channel time-energy and continuum-process results.

## Read the science

Start with [the operational model](science/model.md), then follow the construction or proof route of interest.

| Question | Authoritative account |
|---|---|
| What is counted, what is fixed, and which optimization comes first? | [Model and theorem statements](science/model.md) |
| Why do arbitrary adaptive instruments obey the same cell bound? | [Controlled-interval estimates and the adaptive hybrid](science/intervention_bounds.md) |
| How does the theorem work for one decaying qubit? | [Amplitude damping, exchange collisions and an exact echo](science/amplitude_damping.md) |
| Why does the same law hold in arbitrary finite dimension? | [Intrinsic rate, universal witness and exact dissipative cells](science/dissipators.md) |
| What does the law imply for observation and simulation resources? | [Physical interpretation, accuracy cost and robustness](science/interpretation.md) |
| How does the resolution mechanism constrain an actual sensing record? | [Controlled-noise sensing bridge](science/sensing_bridge.md) |
| How many resolved collisions change global estimation precision? | [Global contact law](science/global_contact_precision.md) |
| How does a limited pulse budget interact with hidden jitter? | [Sharp global timing-jitter law](science/hidden_jitter_precision.md) |
| Why do known displacement and hidden jitter behave differently? | [Timing instruments and local precision](science/timing_precision.md) |
| Which ingredients are inherited and which operational models differ? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

The [scientific synthesis](science/interpretation.md#principal-argument-and-supporting-results) identifies the principal proof chain, the separate sensing consequence and their supporting derivations. The [LLM reading guide](llms.txt) maps these routes and records the distinctions that must survive a summary.

## Learn the project

[**Read the explanatory report (PDF)**](learning/report/Markovian_Resolution_Limit_Report.pdf): a continuous account from quantum states and measurement to temporal resolution, the global contact law and timing information, with worked examples from the earlier analysis. The [sharp hidden-jitter theorem](science/hidden_jitter_precision.md) supplies the subsequent matching result.

The single educational anchor, shared with Noise-Rate-Activated Sensing, is **Ángel Rivas and Susana F. Huelga, _Open Quantum Systems: An Introduction_ (2012)**, using the [open author version, arXiv:1104.5242v2](https://arxiv.org/abs/1104.5242v2). It supplies the dynamical-map, semigroup and microscopic-model foundations. The learning route connects those foundations to the operational law and its separately proved sensing consequence. The companion's [source bridge](https://github.com/GoGoKo699/Noise-Rate-Activated-Sensing/blob/main/learning/ANCHOR.md) develops the same foundation toward the coupling-menu precision separation.

| Reading need | Route |
|---|---|
| Follow the physical mechanism through a complete example | [From a decay curve to an intervention law](learning/TUTORIAL.md), including a one-pulse experiment with equal uncontrolled endpoints. |
| Connect the selected source to this project's notation and assumptions | [Rivas–Huelga anchor bridge](learning/ANCHOR.md). Section numbers refer to the specified open version. |
| Study the full conceptual structure | [30-milestone map](learning/MILESTONES.md): 11 background/preliminary targets and 19 narrative/innovation targets, including the global contact law and hidden-jitter crossover, each with dependencies and scientific sources. |

The [learning guide](learning/README.md) connects these routes. The map is common to every reader. The exact theorem statements, complete proofs and scholarly attribution remain in the scientific pages above.

## Reproduce the finite checks

With Python 3.12 and the pinned dependencies, run from the repository root:

~~~bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
~~~

The checks compare independent channel constructions and exercise reference-assisted adaptive instruments. They cover an exact qubit echo, a centered qutrit example with three nonnormal, noncommuting jumps, and the signed coherence from physical pulse-time fluctuations. The [verification account](verification/README.md) gives the recorded outputs, tolerances and limits. The universal statements follow from the written proofs, not from these finite examples.

## Resource boundaries

The interaction bound includes all system-affecting terms; bath-only evolution is free. Preparation, protected-memory processing and the final readout at fixed $`T`$ are free, while each interior contact with the system is counted. All outcomes are retained, and contact times are classically selected.

For the explicit collision sensor, the separate [global contact theorem](science/global_contact_precision.md) gives worst-case mean-square error of order $`1/[h^2(n+m^2)]`$: coupling, cell duration $`h`$ and nominal compensation are fixed; there are $`n`$ cells, at most $`n-1`$ total contacts and at most $`m`$ inside-cell contacts. The result is uniform over the unknown noise direction on a sufficient fixed frequency band. Its own estimator and adaptive converse charge calibration, rejected records, frame corrections, early readout and the full duration. The [sensing bridge](science/sensing_bridge.md) explains the distinct local-information and bounded-loss comparisons; its [frequency aliases](science/sensing_bridge.md#frequency-aliases-of-the-collision-clock) explain why the band restriction matters.

The [hidden-jitter theorem](science/hidden_jitter_precision.md) uses the same collision clock and contact ledger. The controller can choose a plain cell or one echo whose displacement is independently $`\pm d`$ with known magnitude and an unobserved sign. On a sufficiently small fixed frequency band, the optimal worst-case mean-square error is
```math
R^*_{n,m}(d)=\Theta\!\left(\frac{1}{h^2\left[n+\min\{m^2,m(h/d)^2\}\right]}\right).
```
At zero jitter the minimum is read as $`m^2`$. For a pulse allowance proportional to $`n`$, quadratic global precision is possible exactly at $`d=O(h/\sqrt n)`$. The estimator uses the observed parity path, accounting for the coherence lost when the sign is hidden. Fixed nonzero jitter gives inverse-linear global risk even though [local information at compensation](science/timing_precision.md#why-the-local-calculation-gives-a-different-answer) can still grow quadratically. A [known systematic displacement](science/timing_precision.md#calibrated-systematic-displacement) preserves quadratic global precision in the same linear-allowance regime.

The hiding construction initializes all bath cells at time zero, retains spent cells, and uses an externally prescribed switching schedule. Its bath dimension can grow exponentially in $`(\Lambda/\nu)^2`$. The result is a coupling-and-contact bound, with no claim of efficient bath preparation, autonomous clock implementation or finite-duration control. Independent repetitions of the whole experiment are a separate resource.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
