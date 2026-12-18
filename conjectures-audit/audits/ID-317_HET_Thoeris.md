# Audit Report: ID-317 — Thoeris-Associated Bacterial `HET` Domain NADase

- **Official Title**: *Some Thoeris antiphage systems may cleave NAD+ with a homolog of the fungal cell-death domain HET*
- **Source URL**: https://conjectures.claude.com/genome-gazing/317 (`CATALOG I · CHAPTER VII · CONJECTURE XXXIII`)
- **Audit Date**: 2026-12-18
- **Provisional Primary Verdict**: **`[Prior-Art Warning · Core Mechanism Already Proposed in Fungal Literature]`**
- **Secondary Flag(s)**: `High-Priority Yellow Flag: Putative Catalytic R180/W182/E186 Lie 1–7 aa Outside PF06985 (40–179) | Fold-Convergence Check Pending`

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
1. **Dyrka W et al. (2014)**. *Diversity and variability of NOD-like receptors in fungi*. *Genome Biology and Evolution*. PMID: `25398782` | DOI: `10.1093/gbe/evu251` (established `HET`–`TIR` remote homology and noted bacterial `HET-NB-TPR` architectures).
2. **Clavé C / Saupe SJ et al. (2023)**. *Emergence of the fungal immune system*. *iScience*. PMID: `37213230` | DOI: `10.1016/j.isci.2023.106793` (explicitly discussed establishing `HET` enzymatic activity as fungal NADases).
3. **Clavé C et al. (2024)**. *het-B allorecognition in Podospora anserina is determined by pseudo-allelic interaction of genes encoding a HET and lectin fold domain protein and a PII-like protein*. *PLOS Genetics*. PMID: `38346076` | DOI: `10.1371/journal.pgen.1011114` (explicitly states that remote homology between `TIR` and `HET` suggests a shared NAD+ hydrolysis / secondary-messenger mode of action).
4. **Wojciechowski JW et al. (2022)**. *Exploring a diverse world of effector domains and amyloid signaling motifs in fungal NLR proteins*. *PLOS Computational Biology*. PMID: `36542665` | DOI: `10.1371/journal.pcbi.1010787`.
5. **Ofir G et al. (2021)**. *Antiviral activity of bacterial TIR domains via immune signalling molecules*. *Nature*. PMID: `34853457` | DOI: `10.1038/s41586-021-04098-7` (DefenseFinder `Thoeris` mechanism).

**Boundary Verdict**: The core biochemical hypothesis (**"`HET` is a `TIR`-related domain that may cleave NAD+ in immunity"**) is a **clear prior-art collision** (2014–2024 fungal immunity papers). The **only genuinely novel increment** is the narrow genomic association of bacterial `PF06985` `HET` proteins adjacent to Type III/I Thoeris `SLOG` effectors.

### Dimension 2 & 3: Local Confidence & Active-Site Geometry (Positive-Control Calibrated)

| Metric | Target (`A0ABV7GLV8`, 486 aa) | Positive Control (`AbTir` / `SARM1` `7NAK`) | Notes |
| :--- | :---: | :---: | :--- |
| AlphaFold DB Precomputed Model | **Not Found (HTTP 404)** | `7NAK` (2.90 Å Cryo-EM) | Must run fresh ColabFold / AF3 |
| Local `pLDDT` at `S44/Y45/D115` (inside `PF06985`) | `PENDING_MANUAL_CHECK` | `PENDING_MANUAL_CHECK` | Compare domain core vs. C-term boundary |
| Local `pLDDT` at `R180/W182/E186` (outside `PF06985`) | `PENDING_MANUAL_CHECK` | `PENDING_MANUAL_CHECK` | Crucial test for yellow-flag boundary |
| Inter-Region `PAE` (`40–179` vs. `180–186`) (Å) | `PENDING_MANUAL_CHECK` | `PENDING_MANUAL_CHECK` | Check structural coupling of `E186` to pocket |
| 6-Residue Catalytic Cα RMSD vs. `7NAK` (Å) | `PENDING_MANUAL_CHECK` | `PENDING_MANUAL_CHECK` | Calibrate against `AbTir` vs. `7NAK` |

### Dimension 4: Independent UniProt Domain-Boundary Audit & Cross-Checks

- **Verified UniProt `A0ABV7GLV8` Audit** (*Psychromarinibacter halotolerans*, 486 aa, TrEMBL unreviewed):
  - Sequence verification confirms all 6 claimed residues exist at exact 1-indexed positions: `S44, Y45, D115, R180, W182, E186`.
  - **High-Priority Yellow Flag (Pending 3D Verification)**: UniProt/Pfam maps `PF06985` (`HET` / `IPR010730`) to **aa 40–179**, placing `R180`, `W182`, and the putative catalytic **`E186`** 1–7 residues past the C-terminal HMM boundary (adjacent to `IPR052895` `HetReg/Transcr_Mod` spanning the C-terminal region). Because Pfam HMMs frequently truncate C-terminal domain tails, this is logged as a **high-priority yellow flag** rather than an automatic refutation until ColabFold verifies whether aa 180–186 folds cleanly into the catalytic cleft.
- **Verified Positive-Control Crystal**: **PDB `7NAK`** (2022, 2.90 Å, activated human SARM1 TIR domain with NMN and 1AD; catalytic `Glu642`).
- **Foldseek Web Top-20 Generic α/β Fold Ratio**: `PENDING_MANUAL_CHECK`.
- **HHpred (`PDB_mmCIF70` + `Pfam-A`) Probability & `E186` Coverage**: `PENDING_MANUAL_CHECK`.

### Dimension 5: Minimum-Cost "One-Veto" Wet-Lab Falsification Design

- **Minimal System**: Inducible expression of His-tagged `A0ABV7GLV8` (full-length 1–486 aa and N-terminal 1–220 aa construct spanning `E186`) in *E. coli* BL21(DE3), alongside `AbTir` or *B. cereus* `ThsB` positive control.
- **Direct Readout**: In vivo intracellular NAD+ depletion assay (commercial luminescent NAD/NADH kit) and/or in vitro fluorometric **ε-NAD+ cleavage kinetics** with purified protein.
- **Hard Negative Control**: Catalytic point mutant **`E186A`** (and `D115A/E186A`).
- **Anti-False-Negative Safeguards**: Test both full-length and 1–220 aa truncation (to rule out autoinhibition by the C-terminal 187–486 aa region) and test in the presence of phage infection/co-expressed Thoeris `SLOG` partner if basal activity is autoinhibited.
- **One-Veto Criterion**: If soluble `A0ABV7GLV8` (full-length and 1–220 aa) shows zero ε-NAD+ cleavage and zero NAD+ depletion under conditions where `AbTir`/`ThsB` positive controls are strongly active (and fails to rescue Thoeris phage defense), the independent NADase claim is falsified.
