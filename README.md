# Two silent heave frequencies for a convex section?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers, 50% each including equal supervision and computing resources.

[23-page analysis](proof.pdf) · [Text](proof.md) · [Checks and scope](log.md) · [61 selected development records](development.jsonl)

Can a single convex surface-piercing section undergoing prescribed vertical motion avoid radiating water waves at two distinct frequencies? We do not know. [Yamashita](https://doi.org/10.2534/jjasnaoe1968.1981.150_158) discusses two-frequency designs with a neck. The convexity restriction and exact finite-energy formulation are central here.

* §§3–6: an exact one-frequency family and an obstruction for two centered finite multipoles.
* §§7–10: a vertical moment and stream function comparison when the maximum beam is at the waterline.
* §§11–18: a scalar residual and uniqueness on an expanding band for fixed profiles scaled horizontally.
* §§19–21: simultaneous realization of any finite list of wavenumbers when concavity of the half-width is dropped.

## Checks

Use Python 3.12 with SymPy 1.14 for [identities.py](identities.py), mpmath 1.3 for [energy.py](energy.py) and the standard library for [designs.py](designs.py). Run with assertions enabled.

~~~sh
python3 -B identities.py
python3 -B energy.py
python3 -B designs.py
python3 -B designs.py 1/8 1/4
~~~

The first two commands check the exact family symbolically and by independent energy quadrature. The third checks three leading profiles and rejects seven invalid or out-of-scope cases. Arguments to the last command are distinct rational exponential nodes z = exp(−dk) between zero and one, not wavenumbers. The sufficient size restriction is that the product of 1+z over these nodes be less than two. Increasing the common layer thickness d makes the condition possible for any fixed finite set of positive target wavenumbers. Nodal widths are printed for unit layer thickness before the small horizontal scaling.

The design program certifies the polynomial and matrix inputs to the existence argument, not the size or value of the perturbation at positive width. The analytical results require expert review. No two-frequency convex certificate is claimed.

Build the PDF using Pandoc and pdflatex, [layout.tex](layout.tex) as header, 12 pt newtxtext, A4 paper and 1.15 inch margins. OpenAI Codex (gpt-6.3-astra xhigh) assisted with literature, analysis, implementation, checks and writing.

Original text and data [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); code [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
