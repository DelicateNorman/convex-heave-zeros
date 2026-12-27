# Verification notes, 27 December 2026

## Scope of the search

We checked arXiv, Crossref, OpenAlex, OpenCitations, Semantic Scholar and catalog searches for trapped water waves, wave-free heave, isolated and surface-piercing cylinders, zero damping, sandglass designs and motion trapping. Some search requests were rate limited. We did not find the exact convex two-frequency statement or its resolution. This is not an exhaustive literature claim.

The [1981 two-frequency design paper](https://doi.org/10.2534/jjasnaoe1968.1981.150_158) is close in motivation. We checked its summary, §2, the distinction between an approximate loading calculation and diffraction, and the constriction in the shapes. See also the [2017 sandglass model](https://doi.org/10.1080/17445302.2017.1350932) and [isolated submerged bodies](https://doi.org/10.1017/S0022112007006957) for related engineering settings (abstracts checked). For the two separate conditions on a freely moving body we checked [Wolgamot et al.](https://doi.org/10.1017/jfm.2015.669), (1)–(2).

We used [Ocqueteau and Tucsnak](https://arxiv.org/abs/2504.20523v3), (2.1)–(2.4), to cross-check signs. We compared the geometry and moment calculation of [Maity et al.](https://arxiv.org/abs/2611.14215v1), Assumption 2.1 and Lemma 5.5. Their fixed-obstacle result does not by itself apply to an overhanging forced boundary. The frequency exclusions in [Kuznetsov](https://arxiv.org/abs/1503.02194v1) also include a body equation and use different mode hypotheses.

## Checks and qualifications

* With depth increasing down, the derivative of the stream function along the right contour is the outward fluid flux per unit depth. We checked this directly and, independently, by polar quadrature of the total energy. The first symbolic simplifier left three radical expressions unevaluated. Putting them over common denominators and factoring gave zero in each case.
* At (a,k) equal to (1,1/4), (1,1), (1,4), (5/2,3/5), the energies were about 8.20873062, 2.83897060, 1.80423514 and 14.64257591. With 65-digit arithmetic the two computations differed by less than 1e−44. This is a diagnostic; exact verification uses the formulas.
* In the stream comparison we kept the endpoint case where the column follows a vertical side. In the multipole argument the divided differences remove the diagonal before taking the resultant. The conclusion requires both finite expansions centered at the waterline midpoint.
* We checked the small-k trace factors separately. The high end uses ε^(1/2) k^(3/2) and ε^(3/4) k², so the inverse cube-root band leaves the second term small. Controlling only the uniform residual would not exclude a close pair. The difference estimate uses the projections in both directions.
* Rational one-, two- and five-target designs pass the simplicity and rank checks. The code also rejects duplicate targets, endpoints, malformed or altered coefficients and a failure of the sufficient size condition. The continuity argument fixes the exterior cut for a whole neighborhood of parameters. It gives an existence result without a numerical width and does not preserve convexity for the multiple targets.

The development file contains selected research excerpts and drafts, not a complete transcript.
