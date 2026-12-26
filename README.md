# Magnetic-Ring Star Lifting vs. Traversable Wormhole Extraction

**Working Paper (revised after v0.1.0, DOI release pending)**  
**Author:** Hyeon-Geun Oh (`오현근` / `吳賢根`)  
**Affiliation:** Department of Land Management, College of Humanities and Social Sciences, Cheongju University, Cheongju, Republic of Korea  
**ORCID:** [https://orcid.org/0009-0007-6327-2520](https://orcid.org/0009-0007-6327-2520)

> **Core Thesis (Original Korean):**  
> *"어케 퍼오긴 가서 삽으로 떠올순 없잖아 자석들로 고리를 만들어서 눌러준 다음에 포집기로 가져와야해 웜홀로 퍼올수도 있기야 하겟지만 그랫다간 거기서 100년동안 퍼올리는 물질보다 5분 유지비가 더 비쌀듯"*

This repository contains a Zenodo-ready working paper, reproducible Python calculations, CSV/JSON datasets, generated figures, a LaTeX manuscript, and a Korean executive summary comparing:

1. **Mechanical solid-body "scooping"** of stellar plasma (physically impossible).
2. **Magnetic-ring star lifting** (Criswell-style *Huff-n-Puff* magnetic pinch coils and plasma collector station).
3. **Traversable wormhole extraction** over a 5-minute (300 s) maintenance window versus 100 years of magnetic star-lifting yield.

## Headline Computed Results (Model Calculations)

All figures are computed directly from SI physical constants in `scripts/compare_lifting_vs_wormhole.py` and exported to `data/results.json`. They represent **order-of-magnitude model calculations and characteristic scales**, not empirical measurements.

| Metric | Value | Notes |
| --- | ---: | --- |
| Industrial star lifting (1% $L_\odot$, $\eta=10\%$), 100-yr mass | $6.33 \times 10^{21}\ \mathrm{kg}$ | $\approx 1.06 \times 10^{-3}\,M_\oplus$ ($\approx 3.18 \times 10^{-9}\,M_\odot$) |
| 100-yr full rest-mass equivalent ($E=mc^2$) | $5.69 \times 10^{38}\ \mathrm{J}$ | Upper bound on mass-energy value |
| 100-yr H$\to$He fusion potential ($X=0.73$) | $2.91 \times 10^{36}\ \mathrm{J}$ | $\approx 241\times$ lifting input energy |
| Wormhole static scale $\|E_{\mathrm{MT}}\| = c^4 r_0 / G$ ($r_0 = 1\ \mathrm{m}$) | $1.21 \times 10^{44}\ \mathrm{J}$ | $\approx 2.13 \times 10^5\times$ 100-yr $E_{\mathrm{rest}}$ |
| Wormhole static scale $\|E_{\mathrm{MT}}\| = c^4 r_0 / G$ ($r_0 = 1\ \mathrm{km}$) | $1.21 \times 10^{47}\ \mathrm{J}$ | $\approx 2.13 \times 10^8\times$ 100-yr $E_{\mathrm{rest}}$ |
| Assumed full exotic-matter refresh every $r_0/c$ for 5 min ($c^5 \cdot 300\,\mathrm{s} / G$) | $1.09 \times 10^{55}\ \mathrm{J}$ | Pessimistic assumption, not a derived cost; $r_0$-invariant ($\approx 1.91 \times 10^{16}\times$ 100-yr $E_{\mathrm{rest}}$) |

*Caveat:* The wormhole ratios hold only **if** the exotic-energy requirement is of order $c^4 r_0/G$. That is a characteristic scale, not a lower bound: Visser, Kar, & Dadhich (2003) construct wormhole geometries with arbitrarily small *volume-integrated* exotic matter, for which the ordering can reverse. Such geometries remain constrained by Ford–Roman (1996) quantum inequalities, and no mechanism for producing macroscopic exotic matter is known.

## Repository Structure

```text
.
├── PAPER.md                               # Full English working paper
├── SUMMARY_KO.md                          # Korean executive summary (한국어 요약)
├── README.md                              # Project overview & reproduction guide
├── CITATION.cff                           # Zenodo-compatible citation metadata (SPDX: CC-BY-4.0)
├── LICENSE                                # Dual license notice (MIT code / CC-BY-4.0 paper & docs)
├── references.bib                         # Verified ASCII-compatible BibTeX bibliography
├── scripts/
│   └── compare_lifting_vs_wormhole.py     # Reproducible physics model & plotting script
├── data/
│   ├── results.json                       # Full structured computation output
│   ├── star_lifting_scenarios.csv         # 100-yr magnetic star-lifting scenarios
│   ├── magnetic_pressure_table.csv        # Magnetic pressure & plasma beta table
│   └── wormhole_estimates.csv             # Throat-radius wormhole scaling table
├── figures/
│   ├── fig1_lifting_vs_wormhole_energy.png
│   └── fig2_magnetic_pressure_and_throughput.png
└── paper/
    ├── paper.tex                          # LaTeX manuscript source
    └── paper.pdf                          # Compiled PDF manuscript
```

## Reproducing the Calculations and Figures

```bash
python3 scripts/compare_lifting_vs_wormhole.py
```

Requires Python 3 with `numpy` and `matplotlib`.

## Related Prior Repository

- `https://github.com/ohhyeongeun/stellar-lifting-aestivation-limits-paper` (`v0.1.0`, DOI release pending; no Zenodo DOI minted yet).

## Dual Licensing

- **Paper, documentation, data tables, and figures:** Creative Commons Attribution 4.0 International (`CC-BY-4.0`).
- **Source code and analysis scripts (`scripts/*.py`):** MIT License (`MIT`).

For Zenodo metadata compatibility, `CITATION.cff` specifies the single SPDX identifier `license: "CC-BY-4.0"`. See `LICENSE` for full dual-licensing terms.

## AI-Assistance Disclosure

This working paper, its mathematical exposition, reproducible Python simulation script, LaTeX manuscript, and Korean summary were drafted and edited with AI assistance based on the author's original thesis, conceptual framing, and metadata specifications. All cited literature was verified against published bibliographic sources (zero fabricated DOIs or references). The author retains full responsibility for the final content, interpretation, and scholarly accuracy.

---

**중국어판 / 中文译本:** [PDF](paper/paper.zh.pdf) · [LaTeX](paper/paper.zh.tex) — 내용이 다르면 영어판을 따릅니다. 内容如有出入，以英文版为准。
