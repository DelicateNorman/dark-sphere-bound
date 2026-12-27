# A spherical light barrier around a dark point

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers, 50% each, including equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivation, drafting, code and checks. Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).

[Note (PDF)](proof.pdf) · [Text](proof.md) · [Data](cases.json) · [Selected development record](development.jsonl)

**Open:** can a single regular, coherent transverse Maxwell field with zero central electric field approach the optimal spherical mean intensity at *every* point of a large sphere with relative loss at most a constant times $R^{-2/3}$? The spectrum may depend on the radius. Sections 1–3 give the exact normalization, budget and quantifiers.

**For review:** a construction loses at most one logarithm. Sections 16–20 show a matching logarithmic penalty under concentration of Cartesian azimuthal orders about even one axis, with a quantitative tolerance for leakage. No lower bound of that size is asserted for all fields. Sections 4–8 establish strict loss without a rate.

## Reproduce the finite-radius checks

Run in this directory with Python 3.12 and assertions enabled. Tested with Python 3.12.3; only python-flint is required by the certificate.

```sh
python -m pip install python-flint==0.9.0
python -I shells.py
```

| R | maximizing degree | guaranteed minimum / sharp mean bound | intervals |
|---:|---:|---:|---:|
| 32 | 29 | 0.8118 | 196 |
| 96 | 92 | 0.8820 | 173 |
| 192 | 187 | 0.9045 | 189 |

The certificate uses exact rational angular polynomials and 200-bit Arb real balls for Bessel functions, the inverse cost and comparisons. Section 21 proves the interval test and bounds **all** higher degrees by a Parseval remainder. Only the radial and azimuthal outputs are needed. The meridional intensity is nonnegative. The script also checks rejection at R = 192 of degree 188, a nonmonotone envelope and a requested 0.93 floor. Rejection means failure to certify, not a universal upper bound. The input format describes the supplied three-cosine family; this is not a general field verifier.

## Independent numerical diagnostics

```sh
python -m pip install numpy==2.5.5 scipy==1.18.1 matplotlib==3.11.2
python -I audit.py
python -I phase.py
python -I design.py
python -I figure.py
```

- **audit.py** uses Gauss projection, direct integration of input power and the central field, then direct vector plane-wave integration with the azimuthal integral evaluated analytically. The largest sampled radial/azimuthal discrepancy was below 3e-11 for envelopes divided by 10^7. Full-field sampled minima relative to the mean bound were about 0.81213, 0.88215 and 0.90466. Sampling cannot replace the interval checks.
- **phase.py** checks 450 combinations of order, degree, shift and angle. For each base degree it reports maximum errors of the phase models of Sections 10 and 17 divided by their error scales, then the unscaled error of a constant-frequency model. The first two ratios were below 0.43; the last error exceeded 2 at some points. These are diagnostics, not proposed uniform constants.
- **design.py** generates candidate coefficients by sampled constrained optimization. Multiply the displayed rounded vectors by 10^7 to compare with cases.json. Numerical optimizer output may vary. No optimization result is trusted by the certificate.
- **figure.py** draws the following plot. The horizontal scale changes between panels. Green includes two components only.

![Radial and azimuthal intensity and their sum](shells.png)

## Review path

For the construction check the transition band and the normalization of the radial transfer, then the polar slack in (5) and the degree moment (7). For the converse check that the order truncation follows azimuthal averaging, the moving phases are compared at fixed order, and the cross terms are integrated before the sum over orders. The argument does not approximate large orders by fixed-order asymptotics.

The source and scope comparisons in Sections 23–24 are a targeted search, not a systematic novelty guarantee. The 45 records in development.jsonl include 24 section drafts, six public progress excerpts in Chinese and 15 technical output selections (also in trace.jsonl). Timestamps in UTC. Input excerpts refer to local names of downloaded sources, including d27otb-0/-2/-3 (Zlabek/Xiao/Barredo), d27otd-0 (Dai and Ran) and DLMF sections. Calls may batch independent lookups. Summaries are added labels; excerpts may be shortened. Unrelated material, internal paths and other workspace activity are omitted.

To rebuild the note using Pandoc, pdfLaTeX and the fonts specified in layout.tex:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```
