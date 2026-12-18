# Audit Report: ID-317 — Thoeris-Associated Bacterial `HET` Domain NADase

- **Official Title**: *Some Thoeris antiphage systems may cleave NAD+ with a homolog of the fungal cell-death domain HET*
- **Source URL**: https://conjectures.claude.com/genome-gazing/317 (`CATALOG I · CHAPTER VII · CONJECTURE XXXIII`)
- **Audit Date**: 2026-12-18 (Batch 1 Finalized — AF3, Foldseek, HHpred & Kabsch 10-Atom Superposition Verified)
- **Final Primary Verdict**: **`[Prior-Art Warning · Core Mechanism Already Proposed in Fungal Literature]`**
- **Secondary Flag(s)**: `Pfam Boundary Flag CLEARED (AF3 + HHpred confirm R180/W182/E186 inside HET core) | 5-Res Core Kabsch RMSD 0.558 A (CA) / 0.600 A (CA+CB) vs. 7NAK (det(R)=+1) | Remote-Homology Twilight Zone (0 PDB TIR hits in Foldseek PDB100 & HHpred PDB_mmCIF70)`

---

## Section A: Limitations Already Disclosed by Anthropic (Archived Only — Not Counted as Independent Findings)

- Only 5/17 lineages place `HET` adjacent to effectors, falling below the pre-set 6-lineage threshold; 0/93 standard Type III Thoeris loci in general genome surveys contain intact `HET`.
- The 18-position active-site alignment failed to predict measured enzymatic activity across 154 eukaryotic TIR domains.
- 0/33 `HET`–Thoeris co-folding pairs docked; overall `HET` fold TM-score (0.56) overlaps non-TIR α/β control proteins (0.54–0.67).

---

## Section B: New Independent Audit Evidence

### Dimension 1: Prior-Art & Database Check (Executed 2026-12-18)

| Database | Exact Query | Hit Count | Key Determination |
| :--- | :--- | :---: | :--- |
| EuropePMC | `"HET domain" AND ("TIR" OR "NAD+" OR "NADase" OR "SARM1")` | 37 | **Major Prior-Art Hit**: Fungal immunity literature (2014–2024) already established `HET`–`TIR` remote homology and proposed NADase activity |
| EuropePMC | `"HET domain" AND ("Thoeris" OR "antiphage" OR "SLOG" OR "ThcA")` | 3 | Parallel reviews only; **0** papers directly link bacterial `HET` to Thoeris |
| EuropePMC | `("PF06985" OR "IPR010730") AND ("bacteria" OR "prokaryote" OR "TIR")` | 26 | Includes comparative fungal/bacterial NLR effector surveys |
| EuropePMC | `"A0ABV7GLV8" OR ("Psychromarinibacter halotolerans" AND "HET")` | 0 | Reference protein `A0ABV7GLV8` has zero prior dedicated publications |

**Closest Verified Prior-Art References (Direct Mechanism Overlap)**:
1. **Dyrka W et al. (2014)**. *Diversity and variability of NOD-like receptors in fungi*. *Genome Biology and Evolution*. PMID: `25398782` | DOI: `10.1093/gbe/evu251`.
2. **Clavé C / Saupe SJ et al. (2023)**. *Emergence of the fungal immune system*. *iScience*. PMID: `37213230` | DOI: `10.1016/j.isci.2023.106793`.
3. **Clavé C et al. (2024)**. *het-B allorecognition in Podospora anserina is determined by pseudo-allelic interaction of genes encoding a HET and lectin fold domain protein and a PII-like protein*. *PLOS Genetics*. PMID: `38346076` | DOI: `10.1371/journal.pgen.1011114`.
4. **Wojciechowski JW et al. (2022)**. *Exploring a diverse world of effector domains and amyloid signaling motifs in fungal NLR proteins*. *PLOS Computational Biology*. PMID: `36542665` | DOI: `10.1371/journal.pcbi.1010787`.
5. **Ofir G et al. (2021)**. *Antiviral activity of bacterial TIR domains via immune signalling molecules*. *Nature*. PMID: `34853457` | DOI: `10.1038/s41586-021-04098-7`.

**Boundary Verdict**: The core biochemical hypothesis (**"`HET` is a `TIR`-related domain that may cleave NAD+ in immunity"**) is a **clear prior-art collision** (2014–2024 fungal immunity papers). The **only genuinely novel increment** is the narrow genomic association of bacterial `PF06985` `HET` proteins adjacent to Type III/I Thoeris `SLOG` effectors.

### Dimension 2 & 3: Verified AlphaFold 3 Structure Confidence & 3D Kabsch Catalytic-Core Superposition

| Metric | Target (`A0ABV7GLV8`, 486 aa — AF3 `fold_2026_12_18_18_27`) | Reference / Positive Control (`7UXU` vs. `7NAK`) | Verdict |
| :--- | :---: | :---: | :--- |
| AlphaFold DB Precomputed Model | **Not Found (HTTP 404)** | `7NAK` (SARM1 TIR, 2.90 Å); `7UXU` (`AbTir` TIR) | Ran fresh AF3 Server |
| Global `pTM` / Full-Length Mean `pLDDT` | **`0.91` / `93.06`** (`has_clash = 0.0`) | High-confidence benchmark | **High Confidence** |
| `PF06985` Core (`40–179 aa`) / Overhang (`180–186 aa`) `pLDDT` | **`93.05`** / **`93.62`** (overhang higher than core) | — | **Yellow Flag CLEARED** |
| Key Catalytic Residues `pLDDT` | `S44`: **97.70**, `Y45`: **97.37**, `D115`: **96.05**, `R180`: **94.55**, `W182`: **94.36**, `E186`: **93.41** | — | **High Confidence** |
| Inter-Region `PAE` (`S44/Y45/D115` ↔ `R180/W182/E186`) | **Mean `1.51 Å`** (min `1.00`, max `2.10`) | Tight structural coupling | **High Confidence** |
| **5-Res Core Kabsch `Cα` RMSD** (`S/Y(H)/D/W/E`) | vs. `7NAK`: **`0.558 Å`** \| vs. `7UXU`: **`0.816 Å`** | Positive control `7UXU → 7NAK`: **`0.450 Å`** | **Sub-Ångström Core Match** |
| **5-Res Core Kabsch `Cα+Cβ` (10-Atom) RMSD** | vs. `7NAK`: **`0.600 Å`** \| vs. `7UXU`: **`0.852 Å`** | Positive control `7UXU → 7NAK`: **`0.471 Å`** | **Consistent Orientation** |
| Proper Rotation Determinant `det(R)` (all 6 fits) | **`+1.000000`** (both raw `Vt@Ut` and proper `R`) | **`+1.000000`** (no mirror reflection) | **Chirality Verified** |
| `Cα→Cβ` Vector Tilt Angles (`S/Y/D/W/E`) | vs. `7NAK`: `S 8.89–9.45°`, `Y 8.44–8.99°`, `D 7.90–8.70°`, **`W182 25.64–25.97°`**, **`E186 21.80–22.95°`** (vs. `7UXU`: `W182 23.72–23.88°`, `E186 22.44–23.59°`) | `7UXU → 7NAK`: `2.42°–14.55°` (`S 14.51–14.55°`, `H/Y 5.40–5.51°`, `D 2.42–2.48°`, `W 3.74–3.98°`, `E 4.17–4.28°`) | **Same Cleft Hemisphere; Moderate W/E Tilt** |
| 6-Residue RMSD Including `R180` | **`PENDING_MANUAL_CHECK`** (no verified 1-to-1 TIR crystal counterpart for `R180`) | N/A | **No Unverified Pairing Assumed** |

**Verified Internal `Cα` Distance Matrix (`S, D, W, E`, 18/18 Euclidean Triangle-Inequality PASS)**:

| Structure (Chain A) | Residues (`S / D / W / E`) | `S–D` (Å) | `S–W` (Å) | `S–E` (Å) | `D–W` (Å) | `D–E` (Å) | `W–E` (Å) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`A0ABV7GLV8`** (AF3 `model_0`) | `SER44 / ASP115 / TRP182 / GLU186` | `8.52` | `8.61` | `6.72` | `10.20` | `10.88` | `6.37` |
| **`7NAK`** (SARM1 TIR) | `SER567 / ASP594 / TRP638 / GLU642` | `8.74` | `8.87` | `7.35` | `11.60` | `12.03` | `5.98` |
| **`7UXU`** (`AbTir` TIR) | `SER140 / ASP167 / TRP204 / GLU208` | `9.20` | `9.25` | `7.03` | `12.42` | `12.70` | `6.45` |

*Side-Chain & Geometry Note*: All 15 paired residues carry intact `Cβ` atoms (`|Cα–Cβ| = 1.523–1.544 Å`). After proper Kabsch superposition (`det(R) = +1.000000`), all five `A0ABV7GLV8` `Cα→Cβ` vectors point into the same catalytic-cleft hemisphere as `7NAK` and `7UXU` (zero inverted side chains), though `TRP182` (`25.64°–25.97°`) and `GLU186` (`21.80°–23.59°`) show a ~22°–26° tilt relative to the TIR crystal references (compared with `2.42°–14.55°` in the `7UXU → 7NAK` positive control).

### Dimension 4: Independent Cross-Verification (Foldseek + HHpred — Verified 2026-12-18)

1. **UniProt `A0ABV7GLV8` Sequence Audit**: All 6 claimed residues confirmed (`S44, Y45, D115, R180, W182, E186`). Earlier Pfam/UniProt static annotation (`40–179`) truncated the C-terminal tail by 7 aa; **both AF3 (`pLDDT 93.41–94.55`, `PAE 1.51 Å`) and HHpred (below) independently prove `R180/W182/E186` belong inside the canonical `HET` domain.**
2. **Foldseek Web (`3Di/AA`, non-iterative, query = `fold_2026_12_18_18_27_model_0.cif`)**:
   - **`AlphaFold/UniProt50 v6`**: **20/20 Top-20 hits** are `HET / Heterokaryon incompatibility domain-containing protein` (`Prob = 1.00`, `E = 2.64e-69` to `3.29e-38`, Seq Id `26.7%–56.7%`), spanning 3 bacteria (`Loktanella sp. D2R18`, `Pseudomonadota bacterium`, `Deltaproteobacteria bacterium`) and fungal orthologs. **Not generic α/β noise.**
   - **`PDB100 20240101`**: **3 hits total, 0/3 TIR NADase** (`6adj_A` `Prob 0.03`, `E 7.67`, aa `239–307`; `2ofr_X` `Prob 0.02`, `E 3.25`, aa `412–478`; `2q80_D` `Prob 0.02`, `E 8.54`, aa `207–317`). **Zero experimental PDB hits in the `HET` catalytic core (`aa 40–186`).**
3. **HHpred (`Job ID: 3532592`, `PDB_mmCIF70_4_Nov` + `Pfam-A`, `Neff = 10.819`)**:
   - **Hit #1: `PF06985.18` (`HET`)** — `Probability = 99.3%`, `E-value = 2.1e-11`, `Score = 102`, `Aligned cols = 77`, `Identities = 18%`, `Similarity = 0.501`. **Query `110–186` aligns to Template `44–148/148`**, with exact verified second alignment block `166..186` = `PCELLSLEREDWVSRTWTYQE` (21 aa) and C-terminal catalytic segment **`172..186` = `LEREDWVSRTWTYQE` (15 aa)** cleanly ending at **`E186` ↔ `E148`**.
   - **Hit #2: `PF26639.1` (`Het-6_barrel`)** — `Probability = 98.48%`, `E-value = 3e-7`, `Score = 83.8`, `Aligned cols = 63`, `Identities = 13%`, **Query `417–482`** ↔ Template `159–225`.
   - **`PDB_mmCIF70_4_Nov`**: **0 hits** (no `7NAK`, `7UXU`, or any TIR NADase cleared threshold).

**Cross-Verification Takeaway**: `A0ABV7GLV8` is a genuine, full-length bacterial–fungal **`HET` + `Het-6_barrel`** homolog whose `R180/W182/E186` motif sits cleanly inside the true `HET` core and whose 5-residue core (`S/Y/D/W/E`) superposes onto `7NAK` at `0.558 Å` (`Cα`) / `0.600 Å` (`Cα+Cβ`, `det(R)=+1`). However, global structural/profile homology to **`TIR` NADases (`7NAK`/`7UXU`) lies strictly below Foldseek `PDB100` and HHpred `PDB_mmCIF70` detection thresholds**, and `W182`/`E186` exhibit a `21.8°–26.0°` `Cα→Cβ` tilt, reinforcing that enzymatic NADase activity must be verified directly at the bench.

### Dimension 5: Minimum-Cost "One-Veto" Wet-Lab Falsification Design

- **Minimal System**: Inducible expression of His-tagged `A0ABV7GLV8` (full-length `1–486 aa` and N-terminal `1–220 aa` construct spanning `E186`) in *E. coli* BL21(DE3), alongside **`AbTir` (PDB `7UXU`)** or *B. cereus* `ThsB` positive control.
- **Direct Readout**: In vivo intracellular NAD+ depletion assay (commercial luminescent NAD/NADH kit) and/or in vitro fluorometric **ε-NAD+ cleavage kinetics** with purified protein.
- **Hard Negative Control**: Catalytic point mutant **`E186A`** (and `D115A/E186A`).
- **Anti-False-Negative Safeguards**: Test both full-length and `1–220 aa` truncation (to rule out autoinhibition by the C-terminal `Het-6_barrel` region) and test during phage infection / Thoeris `SLOG` co-expression.
- **One-Veto Criterion**: If soluble `A0ABV7GLV8` (full-length and `1–220 aa`) shows zero ε-NAD+ cleavage and zero NAD+ depletion under conditions where `AbTir` (`7UXU`) / `ThsB` positive controls are strongly active, the independent NADase claim is falsified.
