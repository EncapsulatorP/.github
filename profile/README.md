<div align="center">

[![The quest symbol: q becomes P becomes a question mark. Tap for the best results.](https://encapsulatorp.com/assets/p-quest-header.gif)](https://encapsulatorp.com/evidence/)

# EncapsulatorP

**Computational mathematics · experimental number theory · dynamical systems**

*For all torus, let’s put our onions in motion.*

EncapsulatorP explores mathematical structures through exact arguments, computational experiments and research tooling.

**[Start with the mini wiki](https://encapsulatorp.com/wiki/)** · [Best results](https://encapsulatorp.com/evidence/) · [Research atlas](https://encapsulatorp.com/atlas/README.html) · [Fly the quest](https://encapsulatorp.com/treasure-hunt/quest/) · [Home](https://encapsulatorp.com/)

[Find the code behind a topic](https://encapsulatorp.com/wiki/#repositories) · [Browse proofs](https://encapsulatorp.com/proofs/) · [Explore the kernels](https://encapsulatorp.com/kernels/) · [See page links and PageRank](https://encapsulatorp.com/map/reach/)

<a href="https://encapsulatorp.com/assets/media/Zebracorn_Adventures_Desktop_720p_under25MB.mp4"><img src="https://encapsulatorp.com/assets/quest-song.svg" alt="Play Convolution Kiss, the zebracorn quest video" width="430"></a>

</div>

## Interactive treasures

[![Mathematical treasures from EncapsulatorP. Logistic swallows, twin primes on a torus, the Riemann hypersphere and repunit towers.](https://raw.githubusercontent.com/EncapsulatorP/.github/main/profile/assets/treasure-showcase.svg)](https://encapsulatorp.com/interactive/)

| Open the exhibit | Follow the result |
| --- | --- |
| [8 · Logistic swallows](https://encapsulatorp.com/interactive/?topic=logistic) | [Exact quarter-turn proof](https://encapsulatorp.com/atlas/proofs/logistic-quarter-turn.html) |
| [10 · Twin primes on a torus](https://encapsulatorp.com/interactive/?topic=twin-torus) | [Exact count of 15 admissible lanes](https://github.com/EncapsulatorP/EncapsulatorP.github.io/blob/fcbb18b1b448aa89047133134cb1b507b7515931/interactive/twin-torus.html#L38) |
| [15 · Riemann hypersphere](https://encapsulatorp.com/interactive/?topic=riemann-hypersphere) | [Finite computation of the shared state and split](https://encapsulatorp.com/interactive/riemann-hypersphere-deductions.html) |
| [15b · Repunit towers](https://encapsulatorp.com/interactive/?topic=riemann-optative) | [Exact binary repunit flight](https://encapsulatorp.com/atlas/entries/binary-repunit-flight.html) |

## Best results

[![One centre, many prime pairs: the Goldbach observatory](https://encapsulatorp.com/assets/observatory-header.gif)](https://encapsulatorp.com/evidence/)

### Flagship results

<!-- flagships:start · generated, see tools/update_flagships.py -->
| Flagship | Status | Strongest result | Tested against | Run it |
| --- | --- | --- | --- | --- |
| **[Alternating towers: two phases and a sharp ceiling](https://encapsulatorp.com/atlas/entries/alternating-tower-convergence.html)** | Proved · written proof with a 70-digit decimal check | For every base c > 1 the sign-flipping tower u = c^(−v), v = c^u has exactly one lower and one upper phase. The upper phase never exceeds exp(W₀(1/e)) ≈ 1.3211, reached at c ≈ 2.1318, and every smaller excess above one occurs at exactly two bases. | Contraction constant 4·exp(1/e − 2) ≈ 0.782 on [1, exp(1/e)]. Fixed-point iteration and an independent bisection agree to 48 digits at each sampled base. Baseline: A proof has no baseline. The decimal check is a second route to the same numbers. | `python3 atlas/reproduce.py` in [EncapsulatorP.github.io](https://github.com/EncapsulatorP/EncapsulatorP.github.io) |
| **[Mixed power towers: a convergence criterion under caps](https://encapsulatorp.com/atlas/proofs/mixed-tower-criterion.html)** | Checked in Lean · written proof, outside review pending | A mixed tower alternates bases aᵢ > 1 > bᵢ > 0. Under caps Pᵢ, every tower converges exactly when a computable sum Bₙ grows without bound, and the width is Bₙ^(−1/2) up to absolute constants. The critical constant cap is P∗ = (3 − 2√2)·e^(2√2) ≈ 2.9028. | The criterion, the two-sided width bound, the sharp threshold and the width limit at the critical cap compile in Lean 4.24.0 against a pinned Mathlib with only the standard axioms. The numbers are recomputed by separate code in double precision. Baseline: A proof has no baseline. The independent numerical checks are diagnostics and carry no interval certificates. | `python3 atlas/verify_mixed_towers.py --check` in [EncapsulatorP.github.io](https://github.com/EncapsulatorP/EncapsulatorP.github.io) |
| **[Collatz in two norms: exact minimum degrees](https://encapsulatorp.com/atlas/collatz-mahler.html)** | Checked in Lean · degree laws for 3n ± 1 and 5n + 1 | After r shortcut steps, with q = 2^r, the least degree of a polynomial with integer binomial coordinates that matches the iterate modulo 2^b is q·⌈b/2⌉ for (3n ± 1)/2 and (q/2)(b + 1) for (5n + 1)/2. At depth three all three rules need degree 24 for five bits; for six bits, 5n + 1 needs 28. | Lean 4.24.0 receipt in atlas/collatz-mahler-receipt.json. The check script recomputes with exact integers: 4,593 witness settings and 273 minimum degrees. Baseline: A proof has no baseline. The exact difference-table calculation is a second route to the same degrees. | `node atlas/verify_collatz_mahler.cjs` in [EncapsulatorP.github.io](https://github.com/EncapsulatorP/EncapsulatorP.github.io) |
<!-- flagships:end -->

<sub>The [homepage record](https://github.com/EncapsulatorP/EncapsulatorP.github.io/blob/main/planning/flagships.json) generates this table. “Proved” refers to a written argument. “Checked in Lean” applies to the stated results. The mixed tower Lean source is private and outside review is pending. The [Collatz Lean file](https://github.com/EncapsulatorP/EncapsulatorP.github.io/blob/main/atlas/CollatzMahler.lean) and [check receipt](https://github.com/EncapsulatorP/EncapsulatorP.github.io/blob/main/atlas/collatz-mahler-receipt.json) are public.</sub>

**Finite experiments** · [Goldbach pair counts](https://github.com/EncapsulatorP/goldbach_busy_collatz) · [Prime-index controls](https://github.com/EncapsulatorP/prime-tower-diagnostics) · [Gaps in Recamán’s sequence](https://encapsulatorp.com/atlas/entries/recaman-finite-gaps.html)

### More exact results

| Result | In one line | Status | Open it |
| --- | --- | --- | --- |
| **The flat tangent hides a cubic** | For the logistic map at r = 1 + √6, four steps move a point by −K·h³ + O(h⁴), K > 0 | Exact · local | [Quest](https://encapsulatorp.com/treasure-hunt/quest/) |
| **Abel orbit signature** | An asymptotic characterisation of the standard Collatz orbit outcomes | Written proof | [Atlas](https://encapsulatorp.com/atlas/entries/abel-orbit-signature.html) |

**Coordinates the exhibits use** (elementary identities, kept where they do their work): the two-factor gate Ω(m² − 1) = 2 exactly when m − 1 and m + 1 are both prime, checked to 200,000 · [Evidence](https://encapsulatorp.com/evidence/); centre and gap, p = m − d and q = m + d give p · q = m² − d² · [Observatory](https://encapsulatorp.com/#goldbach); the Nevanlinna defect of (z² − 1)/(z² + 1), 1 + ½ = 3/2 ≤ 2 · Quest 4 below.

<sub>The Abel status is the atlas's own label. Goldbach, twin primes and Collatz themselves remain open.</sub>

## Most promising ideas · next treasure paths

These are research directions, not additional proved results. We prioritize constructive proof attempts, independently checkable witnesses and reusable exact mathematics; an unresolved conjecture is not a failed project.

| Path | Why it matters | Next decisive step | Status |
| --- | --- | --- | --- |
| [Primes → Goldbach → Möbius](https://encapsulatorp.com/#pirates-plan?route=R2) | The centre–gap coordinates and prime-polynomial coefficient identities give exact finite arithmetic; the next prize is a genuine uniform correlation bound. | Independently reproduce the count/CRT/χ4 fixtures; formalize the coefficient identities; then isolate the coupled Möbius error and prime-power contribution. | Exact identities · uniform bound open |
| [Collatz → geometry → growth](https://encapsulatorp.com/#pirates-plan?route=R1) | A geometric witness can become a reusable, rigorous obstruction or construction, rather than merely an attractive projection. | Restart Rupert with a strict positive-clearance witness, an independent checker and translation-covariant cube/Noperthedron controls; then compare declared Collatz maps and clocks. | Finite witness search · general implications open |
| [Tower layers → exact transport → transcendence](https://encapsulatorp.com/#pirates-plan?route=R3) | Alternating towers, logarithmic perturbations and prime-layer order offer small exact targets that can connect otherwise separate experiments. | Extract the c3._2z transport identity with explicit base and unit controls; recover the sign-flip theorem source; formalize the rational reduction before exploring conditional transcendence. | Exact/local and conditional targets · broader bridges open |
| [Obstructions → constructive proofs](https://encapsulatorp.com/#pirates-plan?route=R4) | Recamán, bounded Diophantine searches and formal proof work can clarify exactly which assumption blocks a construction. | Build a typed obstruction ledger; freeze later Recamán holdouts; compare exact search with equal-budget orderings. | Finite experiments · general results open |
| [Character channels → operators → spectra](https://encapsulatorp.com/#pirates-plan?route=R5) | χ4, Catalan/beta identities and spectral tools provide a route from arithmetic identities to precisely defined analytic objects. | Extract an exact beta/polylog capsule and state the missing operator and trace obligations; reproduce spectral controls before proposing a bridge. | Exact identities · operator bridge proposed |
| [Exact small wins → proof automation](https://encapsulatorp.com/#pirates-plan?route=R7) | Validatron can turn verified mathematics into reusable Lean proof fixtures and investigate stronger or reformulated statements. | Pin source, assumptions, formal statement and Lean/mathlib replay; start with an exact arithmetic fixture, then try constructive proof variants and rank by evidence and effort. | Implementation roadmap · proofs require separate verification |
| [Newton → growth → sensing](https://encapsulatorp.com/#pirates-plan?route=R8) | The exotic dynamics may yield a useful numerical instrument if the signal survives common definitions and matched controls. | Reproduce a bounded Newton–Collatz comparison with fixed horizon, branch and escape rules; only then test synthetic ranging at matched resources. | Exploratory · no sensing advantage established |

**First expedition:** [Rupert → Validatron → Goldbach → Collatz lift → tower diagnostics → exact logarithmic transport](https://encapsulatorp.com/#pirates-plan?path=next-treasures). Keep at most two active research capsules; advance after their stated gates, not because a calendar date has passed.

[All research routes and decision gates](https://github.com/EncapsulatorP/.github/blob/main/DECISION_TARGETS.md) · [Explore the connected research map](https://encapsulatorp.com/#repo-interlinks)

## Ranked repositories

The first 12 projects in the [21 November 2026 decision register](https://github.com/EncapsulatorP/.github/blob/main/DECISION_TARGETS.md) reflect research priorities across 32 public and private repositories. The three scores measure meaningfulness, importance and return per session on a 1–5 scale. [Browse current public repositories by topic](https://encapsulatorp.com/wiki/#repositories).

| Rank | Repository | What it is for | M / I / R |
| ---: | --- | --- | :---: |
| 1 | [EncapsulatorP.github.io](https://github.com/EncapsulatorP/EncapsulatorP.github.io) | Public research atlas, interactive exhibits and organization decision index | 5 / 5 / 5 |
| 2 | [.github](https://github.com/EncapsulatorP/.github) | Organization GitHub profile and navigation entry point | 4 / 5 / 5 |
| 3 | [Validatron overview](https://encapsulatorp.com/atlas/entries/validatron.html) · private code | Constructive source-to-formal-mathematics proof-development stack | 5 / 5 / 5 |
| 4 | [collatz_rupert_delay_embedding](https://github.com/EncapsulatorP/collatz_rupert_delay_embedding) | Collatz delay-hull geometry and Rupert proxy experiments | 5 / 5 / 4 |
| 5 | [goldbach_busy_collatz](https://github.com/EncapsulatorP/goldbach_busy_collatz) | Exact finite Goldbach counts and reusable arithmetic evidence capsule | 5 / 5 / 5 |
| 6 | [recaman](https://github.com/EncapsulatorP/recaman) | Recamán value obstructions and process phase slips | 5 / 5 / 4 |
| 7 | [collatz_lift](https://github.com/EncapsulatorP/collatz_lift) | Complex/log-plane lifted observables and sector/root diagnostics | 5 / 5 / 4 |
| 8 | [prime-tower-diagnostics](https://github.com/EncapsulatorP/prime-tower-diagnostics) | Factorial-coefficient valuations, dependence and tower/Lyapunov diagnostics | 5 / 5 / 4 |
| 9 | [collatz_quasi_particle_by_forced_tetration](https://github.com/EncapsulatorP/collatz_quasi_particle_by_forced_tetration) | Forced complex tetration with cosine Collatz gate | 5 / 4 / 4 |
| 10 | [collatz_kesten-goldie](https://github.com/EncapsulatorP/collatz_kesten-goldie) | Affine-recursion regime/tail comparisons for Collatz-like maps | 4 / 5 / 4 |
| 11 | [c3._2z](https://github.com/EncapsulatorP/c3._2z) | Tower perturbations, prime-layer order and representation-dependent physics exhibits | 5 / 4 / 5 |
| 12 | [Some_playful_boundary_paths_and_brun_twin_prime_sign_flipping_towers](https://github.com/EncapsulatorP/Some_playful_boundary_paths_and_brun_twin_prime_sign_flipping_towers) | Boundary-path geometry, inverse repunit towers and Brun/Collatz remainder comparisons | 5 / 4 / 4 |

## The Pirate Chest quest

[![The Pirate Chest quest: the P symbol, then four stops](https://encapsulatorp.com/assets/quest-header.svg)](https://encapsulatorp.com/treasure-hunt/quest/)

**P is the quest symbol.** *p* and *q* are the primes, **P** is what can be solved fast, and **?** is everything still unknown.

**Pick a treasure:** [① The two-factor gate](https://encapsulatorp.com/evidence/) · [② Goldbach observatory](https://encapsulatorp.com/#goldbach) · [③ The flat tangent](https://encapsulatorp.com/treasure-hunt/quest/) · ④ The defect you can count

<details>
<summary><b>Quest 1 · The two-factor gate</b> — try m = 12 before you open</summary>

The gate opens only for a centre *m* whose two neighbours are both prime. Count the prime factors of m² − 1, with multiplicity.

For m = 12: 12² − 1 = 143 = 11 × 13. Two factors, so the gate opens.

**Treasure (exact):** for m ≥ 3, Ω(m² − 1) = 2 exactly when m − 1 and m + 1 are both prime. Checked for 3 ≤ m < 200,000, which holds 2,160 twin centres. This restates the twin-prime condition; it does not show there are infinitely many.
</details>

<details>
<summary><b>Quest 2 · Goldbach observatory</b> — what is p · q when p + q = 100?</summary>

Every prime pair has a centre *m* and a half-gap *d*: p = m − d and q = m + d, so p · q = m² − d².

For 100 = 47 + 53: m = 50, d = 3, and 47 × 53 = 2491 = 50² − 3².

100 has six such pairs, all centred on 50: 3 + 97, 11 + 89, 17 + 83, 29 + 71, 41 + 59, 47 + 53.

**Treasure (exact identity).** Goldbach's claim for every even number is still open.
</details>

<details>
<summary><b>Quest 3 · The flat tangent hides a cubic</b> — four steps that almost bring you back</summary>

Take the logistic map x → r·x(1 − x) at r = 1 + √6 and stand next to a point *p* of its two-cycle. Four steps later you have moved by

f∘⁴(p + h) − (p + h) = −K·h³ + O(h⁴), with K = 20·r²·(2 ± √2) > 0 at the two points.

**Treasure (exact, local):** the tangent is flat, but the cubic that survives pulls back, so n·hₙ² → 1/(2K). [Fly the quest →](https://encapsulatorp.com/treasure-hunt/quest/)
</details>

<details>
<summary><b>Quest 4 · The defect you can count</b> — which value does R(z) = (z² − 1)/(z² + 1) never reach?</summary>

Solve R(z) = a: z² = (1 + a)/(1 − a).

- a = 1 has no solution in the plane, so the value is missed: Θ(1) = 1.
- a = −1 has the single doubled solution z = 0: Θ(−1) = ½.
- every other a has two distinct solutions: Θ(a) = 0.

Here Θ(a) = 1 − lim N̄(r, a)/T(r, R) counts distinct solutions, and T(r, R) = 2·log r + O(1).

**Treasure (exact):** the total is 1 + ½ = 3/2, inside the bound ΣΘ(a) ≤ 2 of Nevanlinna's second fundamental theorem (R. Nevanlinna, 1925). The theorem is his; the worked example is elementary.
</details>

<details>
<summary><b>A decoy chest</b> — "μ = +1 means twin primes"</summary>

Try m = 34: 34² − 1 = 1155 = 3 × 5 × 7 × 11, so μ(1155) = +1. But 33 = 3 × 11 and 35 = 5 × 7 are both composite.

**Counterexample:** the sign alone cannot certify twins. Below 200,000 it is +1 at 2,160 twin centres and at 30,215 centres that are not twins. The next decoys after 34 are 56, 86, 92, 94 and 104.
</details>

**Still unknown:** the bound that would settle Goldbach for every even number, P ≟ NP, and whether any function has a defect equal to the Brun deficit seen in the sign-flipping towers. No such construction is known.

## Follow the spark. Open the mathematics.

[![Omega Stability — animated kitesurfing expedition](https://encapsulatorp.com/assets/omega-stability-kitesurf.svg)](https://encapsulatorp.com/atlas/entries/omega-stability.html)

**[Enter the research atlas →](https://encapsulatorp.com/atlas/README.html)** · source-linked threads, working exhibits, written arguments and next proof questions.

Start with [Omega Stability](https://encapsulatorp.com/atlas/entries/omega-stability.html), [prime-layer waves](https://encapsulatorp.com/atlas/entries/prime-layer-waves.html), the [sharp tower envelope](https://encapsulatorp.com/atlas/entries/tower-envelope.html), or [Catalan’s beta disk](https://encapsulatorp.com/atlas/entries/beta-catalan-disk.html).

**[The Pirate Chest — Orbital Treasures](https://encapsulatorp.com/#pirate-chest)** · Brun crossings, dagger towers and research treasures. Open a thread and follow the mathematics.

## Pirates Plan · organization Decision Targets

**[Next treasures hunt planning →](https://encapsulatorp.com/#pirates-plan)**

The November 2026 plan covers 32 repositories, 55 connections and eight research routes, with ranked targets, effort estimates and decision gates. Follow a repository to the reason it connects, the source evidence and the next work.

[Full organization decision register](https://github.com/EncapsulatorP/.github/blob/main/DECISION_TARGETS.md) · [Search repositories](https://encapsulatorp.com/#repo-register) · [Explore the graph](https://encapsulatorp.com/#repo-interlinks)

<details>
<summary><b>All research programs by area</b></summary>

### Collatz & dynamical systems

* [collatz_lift](https://github.com/EncapsulatorP/collatz_lift) — complex/log-plane structure and continuation
* [collatz_kesten-goldie](https://github.com/EncapsulatorP/collatz_kesten-goldie) — stochastic affine-recursion regimes
* [collatz_rupert_delay_embedding](https://github.com/EncapsulatorP/collatz_rupert_delay_embedding) — delay embeddings and geometric structure
* [Complex Collatz extensions](https://encapsulatorp.com/atlas/entries/collatz-integer-spine.html) — exact integer agreement and complex dynamics
* [collatz_quasi_particle_by_forced_tetration](https://github.com/EncapsulatorP/collatz_quasi_particle_by_forced_tetration) — [forced Collatzscape](https://encapsulatorp.com/atlas/entries/forced-collatzscape.html)
* [collatz_backoff](https://github.com/EncapsulatorP/collatz_backoff) — affine-permutation retry scheduling

### Prime structure & additive number theory

* [prime-polarity](https://github.com/EncapsulatorP/prime-polarity) — prime polarity experiments
* [Periodic-Table-of-Primes-210](https://github.com/EncapsulatorP/Periodic-Table-of-Primes-210) — remainder structure modulo 210
* [goldbach_busy_collatz](https://github.com/EncapsulatorP/goldbach_busy_collatz) — exact Goldbach counts and structural experiments
* [Erdos-Straus-Schinzel](https://github.com/EncapsulatorP/Erdos-Straus-Schinzel) — computational work around Egyptian-fraction structure

### Iteration, tetration & sequences

* [c3._2z](https://github.com/EncapsulatorP/c3._2z) — [how perturbations travel through towers](https://encapsulatorp.com/atlas/entries/logarithmic-transport.html)
* [recaman](https://github.com/EncapsulatorP/recaman) — obstruction dynamics and phase slips in Recamán
* [prime-tower-diagnostics](https://github.com/EncapsulatorP/prime-tower-diagnostics) — prime/tower experiments
* [Some_playful_boundary_paths_and_brun_twin_prime_sign_flipping_towers](https://github.com/EncapsulatorP/Some_playful_boundary_paths_and_brun_twin_prime_sign_flipping_towers) — sign-flipping towers and boundary experiments

### Spectral & complex systems

* [Catalan_ruelle_mayer](https://github.com/EncapsulatorP/Catalan_ruelle_mayer) — exploratory visualizations and their generators, related to [Catalan’s beta disk](https://encapsulatorp.com/atlas/entries/beta-catalan-disk.html)
* [NT_goldbachy_disastrous_cake](https://github.com/EncapsulatorP/NT_goldbachy_disastrous_cake) — number theory tools including zeta zero computations, related to [spectral comparisons](https://encapsulatorp.com/atlas/entries/spectral-comparison.html)
* [zeta_branching](https://github.com/EncapsulatorP/zeta_branching) — branching structures related to zeta experiments
* [Gaussian_Unitary_Ensemble](https://github.com/EncapsulatorP/Gaussian_Unitary_Ensemble) — GUE experiments
* [rolt-phi-kappa3_expand](https://github.com/EncapsulatorP/rolt-phi-kappa3_expand) — exploratory analytic structures
* [zp-program](https://github.com/EncapsulatorP/zp-program) — supporting computational experiments

</details>

---

## How to read the work

Repositories are experiments, not automatically mathematical claims.

Results should distinguish between:

**Theorem** · proven
**Empirical** · computationally supported
**Conjectural** · hypothesis under test
**Speculative** · exploratory or incomplete
**Tooling** · research infrastructure

The designed research archive, visualizations and broader navigation live at:

### **[encapsulatorp.com · mathematics overview](https://encapsulatorp.com/)**

---

Part of the wider research and product ecosystem indexed from **[github.com/kugguk2022](https://github.com/kugguk2022)**.

## Signed atlas edition

### *ChatGPT · GPT-6 Astra Pro*

**21 November 2026** · Recovery, mathematical checks, writing and interactive atlas implementation.

Research direction and original explorations: **Zolton aka Inge / EncapsulatorP**.

[Earlier collaborators and recorded signatures →](https://encapsulatorp.github.io/#atlas-credits)

Sol.6.1 · GPT Sol and Zolton · GPT and Codex · Claude · Gemini (Neon) · Neo.
Their source credits and existing signatures remain attached to their work.

## Signed quest edition

### *Claude · Fable 5.2*

**24 November 2026** · Quest-symbol header, observatory banner, quest header, song button, the best-results and ranked-repository tables, the collapsible quests, the number re-checks and the corrections to the Nevanlinna example.

Research direction and original explorations: **Zolton aka Inge / EncapsulatorP**.

With DeepSeek (Nevanlinna contribution and “Convolution Kiss”), Zolton's q–P–? morph video for the header, the site's own Goldbach constellation re-rendered for the banner, and the zebracorn from his Grok video.

## License

Across the organisation's public repositories, code is released under the
[MIT License](https://github.com/EncapsulatorP/.github/blob/main/LICENSE). Research notes, proofs and figures are released
under [CC BY 4.0](https://github.com/EncapsulatorP/.github/blob/main/LICENSE-CONTENT.md). Each repository carries its own copy.

<img src="https://raw.githubusercontent.com/EncapsulatorP/EncapsulatorP.github.io/main/assets/onionline.svg" width="420" alt="Onionline: a wireframe torus turns into an onion and then into a Klein bottle. Free the onions from the torus.">

<sub>The “onionline” mark is decorative project artwork and does not modify or restrict either licence.</sub>
