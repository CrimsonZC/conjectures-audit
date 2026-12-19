# Independent Computational Falsification & Prior-Art Audit of Claude Conjectures
https://github.com/CrimsonZC/conjectures-audit/edit/main/README.md
An independent, reproducible computational falsification and prior-art audit of **five under-examined enzymology, catalytic-mechanism, and protein-domain hypotheses** from Anthropic's [Claude Conjectures](https://conjectures.claude.com/) catalog (released December 17, 2026).

Instead of summarizing AI-generated hypotheses, this repository applies a standardized **Five-Dimension Audit Protocol (v2.0)** to separate genuinely novel, wet-lab-ready leads from prior-art collisions and structural/bioinformatic artifacts.

## Methodological Highlights (Protocol v2.0)

- **Strict Anti-Parrot Separation (Section A vs. Section B)**: Every audit file physically isolates limitations already disclosed on `conjectures.claude.com` (**Section A**, archived for completeness only) from genuinely new independent findings (**Section B**: EuropePMC prior-art collisions, UniProt/PDB domain-boundary anomalies, and independent tool cross-checks).
- **Positive-Control Relative Calibration**: Local `pLDDT`, `PAE`, `ipTM`, and active-site superposition RMSD are never judged against arbitrary absolute cutoffs alone; each target is benchmarked side-by-side against a verified experimental crystal/complex positive control (and sequence-ablation negative control) from the same enzyme family.
- **Gray-Zone Remote Homology Logic**: Distinguishes standard homology (`HHpred > 90%`, `Foldseek E < 1e-5`) from remote structural twilight zones by quantifying the fraction of generic α/β folds in Foldseek Top-20 hits alongside proper-rotation (`det(R)=+1`) catalytic-core `Cα`/`Cα+Cβ` 3D geometry.
- **Composite Verdicts (`Primary Verdict` + `Secondary Flag`)**: Records prior-art collisions first without burying independent structural or mechanistic red flags.
- **Zero-Hallucination & Full Reproducibility**: Every literature count, PMID, DOI, UniProt boundary, PDB metadata field, and 5-model AF3 / Kabsch metric was computed live on **2026-12-18**; all unverified or pending manual items are explicitly marked `PENDING_MANUAL_CHECK`.

## Executive Summary (Top 5 Audited Conjectures)

| Rank / ID | Conjecture Topic | Primary Verdict | Secondary Flag & Key Verified Metrics | Prior-Art Boundary vs. Blind Spot | Decisive Manual Check (`evidence/`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **#1 [`ID: 280`](audits/ID-280_PurZ_antiphage.md)** | Bacterial `PurZ`-like antiphage cassette | `Provisional: Novel Blind Spot (Pending Geometry)` | Component prior art exists (`dCTPdeaminase`, Tal 2022); test both `ATP`/`GTP` & operon gating | Components known; 3-gene bacterial `PurZ` defense cassette is novel (`0` direct hits) | `ID-280_AF3_PurZ_dGMP.png` (vs. `6FM1`) |
| **#2 [`ID: 317`](audits/ID-317_HET_Thoeris.md)** | Thoeris bacterial `HET` NADase | **`Prior-Art Warning (FINAL — Batch 1)`** | Pfam flag **CLEARED** (AF3 `pLDDT 93.4–97.7`, `PAE 1.51 Å`; HHpred `PF06985.18` `99.3%`, `172..186` ends at `E186↔E148`); 5-res Kabsch vs. `7NAK`: **`0.558 Å` (`Cα`) / `0.600 Å` (`Cα+Cβ`, `det(R)=+1`)** with `W182`/`E186` `21.8°–26.0°` tilt (`R180` `PENDING_MANUAL_CHECK`); **0 TIR hits** in `PDB100`/`PDB_mmCIF70` | `HET` = `TIR`-like NADase proposed 2014–2024; `Het-6_barrel` confirmed (`98.5%`) | Batch 1 Complete (`R180` 6-res pairing `PENDING_MANUAL_CHECK`) |
| **#3 [`ID: 163`](audits/ID-163_YgiC_DUF1190.md)** | `YgiC`/`YjfC` modifying `YgiB`/`YjfM` tails | **`Novel Blind Spot: SMGG Threading vs. Compartment Paradox (FINAL — Batch 1)`** | `ΔSMGG` negative control (`0/5` insertion vs. `5/5` mature `YgiB`, `OXT→ATPγ 2.21–3.33 Å`) proves **`pair_ipTM ~0.83–0.84` alone is insufficient** and `SMGG` strictly drives pocket threading; `YjfC–YjfM` replicates `5/5` (`HWGG` `pLDDT 41.4–55.2`); `GGGG` failed (`3/5` N-term backward); UniProt `GO:0009279` + SignalP 6.0 + DeepTMHMM2 triple-corroborate export paradox across `YgiB` & `YjfM` | Small-peptide ligase & `YgiB` OM annotation known; native `DUF1190` tail covalent modification is novel | Batch 1 Complete (AF3 suite + SignalP 6.0 + DeepTMHMM2) |
| **#4 [`ID: 139`](audits/ID-139_Acidobacteria_Oglc.md)** | Acidobacteria EGF *O*-glucosylation | `Provisional: Novel Blind Spot (Pending Alignment)` | Contig-end read conflict (201 nt) + bacterial GT8 false-ortholog risk | Prokaryotic animal-type EGF *O*-glucosylation 3-enzyme cassette is novel (`0` hits) | `ID-139_SignalP_DeepTMHMM.png` + `ID-139_ChimeraX_4WLG.png` |
| **#5 [`ID: 275`](audits/ID-275_U32_sterol.md)** | Bacterial `U32` O₂-independent sterol step | `Provisional: Novel Blind Spot (Weak Stats)` | Blind F1 rank #43; `UbiU` already acts on hydrophobic polyisoprenoids (2019/2024); check `UbiT`/`SCP2` lipid carrier | `U32` prephenate hydroxylation known; `U32` in sterol epoxidation is novel (`0` hits) | `ID-275_AF3_U32_vs_P45527.png` + `UbiT`/`SCP2` neighborhood check |

## Repository Structure

```text
conjectures-audit/
├── README.md
├── METHODOLOGY.md
├── audits/
│   ├── ID-280_PurZ_antiphage.md
│   ├── ID-317_HET_Thoeris.md
│   ├── ID-163_YgiC_DUF1190.md
│   ├── ID-139_Acidobacteria_Oglc.md
│   └── ID-275_U32_sterol.md
├── data/
│   └── prior_art_queries.csv
└── evidence/
    └── README.md
```

## Exclusion Criteria (Anti-Collision Scope)

To maximize independent value and avoid duplicating Anthropic's wet-lab work or heavily covered headlines, all 5 audited entries were selected from `Enzymes and metabolism` while strictly excluding:
- Anthropic's 4 preliminary wet-lab validations (FRIDGE RNA-guided DNA-cutting enzymes, 50-year bacterial enzyme mystery, coral DNA-cutting enzyme, animal self-splicing inteins);
- Prior Sep–Nov 2026 releases (ART, scorpion neurotoxin minibinders, prokaryotic vault particles);
- Headline catalog entries (4/8/16-base genetic codes, 23rd amino acid in soil bacteria, overlooked human brain gene, hummingbird killer T cells, shark olfactory receptors).

## License

MIT License (audit reports, methodology, and query tables). All upstream conjecture content belongs to Anthropic (`conjectures.claude.com`).
