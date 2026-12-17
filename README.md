# Real reduction and spectral exclusions for the six-dimensional KCBS problem

[Ten-page note](proof.pdf) · [Statement and sources](overview.md) · [Checks](checks.txt) · [Research record](log.md)

Supplement to [Physics Commons #2558](https://github.com/OpenRSI-Foundation/physics-commons/issues/2558). Partial results for review. The six-dimensional question is still open in this work. A complex counterexample would imply a real one in the same dimension. No witness is claimed.

* With five rank-two projections, [five scalar invariants](invariants.md) give the feasible region, a sextic and a sign test. The second eigenvalue bound uses a compression of the Schur comparison of Ma.
* With a single ray, use [the caps](real.md), [formula (4) and phase alignment](pushing.md), then [two exclusions](sector.md) with the [low-end certificate](corners.md). Only a split spectrum on the opposite edge remains in the transverse model.
* Alternatively, the [spectral moves](pushing.md) and a [smaller polynomial certificate](scalar.md) prove reality without the two exclusions. Both routes use (4).

From this directory, Python 3.12.3 with SymPy 1.14.0 and python-flint 0.9.0, assertions enabled:

~~~sh
python3 -B profile.py
python3 -B second.py
python3 -B gap.py
python3 -B box.py
python3 -B audit.py
python3 -B scalar.py
python3 -B interpolate.py
~~~

The sample checks test identities and stress the bounds, not the existence of a counterexample. The sign proofs use integer polynomial arithmetic. To rebuild the PDF use **python3 -B render.py** with Pandoc and pdfLaTeX (including newtx, sourcesanspro, titlesec and fancyhdr).

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. Tools: OpenAI Codex (gpt-6.3-astra xhigh) for research, derivation, verification, coding and writing. Original text and data CC BY 4.0, original code Apache-2.0. See [sources](overview.md) and [log](log.md) for attribution and software.
