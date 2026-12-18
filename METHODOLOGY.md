# Five-Dimension Audit Protocol (v2.0)

This document defines the standardized, reproducible criteria used to audit biological hypotheses from `conjectures.claude.com`.

## Core Principles

1. **Anti-Parrot Physical Separation**: Every audit separates **Section A** (*Limitations Already Disclosed by Anthropic*, archived for context only) from **Section B** (*New Independent Audit Evidence*). Disclosed weaknesses are never repackaged as novel findings.
2. **Positive-Control Relative Calibration**: No structure-prediction metric (`pLDDT`, `PAE`, `ipTM`, or active-site RMSD) is interpreted in isolation. Every conjecture is evaluated alongside **at least one experimentally validated positive control** from the same enzyme/domain family.
3. **Zero-Hallucination & Explicit Pending Slots**: Only directly verified API/database outputs and screenshots are recorded as facts. Unexecuted web-server checks remain explicitly marked `PENDING_MANUAL_CHECK`.

---

## Dimension 1: Prior-Art & Database Collision Check

- **Mandatory Databases**: EuropePMC (full-text search), PubMed, bioRxiv/medRxiv, UniProt/InterPro annotations, and domain-specific databases (e.g., DefenseFinder, PADLOC for antiphage systems).
- **Mandatory Query Design** (minimum 3 structured queries per conjecture, logged verbatim in `data/prior_art_queries.csv` with exact hit counts and date):
  1. `(<Pfam/InterPro ID> OR <family name>) AND (<catalytic mechanism / substrate / pathway>)`
  2. `(<representative protein / UniProt / PDB>) AND (<target taxon / partner system>)`
  3. Historical alias search (e.g., `DUF` numbers, `HELL`/`HET`, `AltSQE`/`UbiU`).
- **Classification**:
  - **Novel Blind Spot**: Zero peer-reviewed papers, preprints, or curated defense/enzyme databases connect the target protein family/domain to the claimed catalytic or pathway role.
  - **Prior-Art Warning (Full or Partial Overlap)**: Peer-reviewed literature, preprints, or curated databases already report or explicitly propose the core mechanism or domain–function link, even under a different name or organism.

## Dimension 2: Local Structure Confidence Audit (Positive-Control Calibrated)

- **Scope**: Measure confidence specifically within an **8 Å sphere around putative catalytic/ligand-binding residues** (never rely solely on full-length mean `pLDDT`).
- **Calibration**: Run the target and its designated holo-crystal/complex positive control under identical ColabFold / AlphaFold Server settings.
- **Decision Bands** (always interpreted relative to the positive control):
  - **High Confidence**: Local pocket `pLDDT >= 85`, intra-pocket `PAE <= 4.0 Å`; complex `ipTM >= 0.70` (or within 0.10 of positive control).
  - **Caution Zone**: Local `pLDDT` `70–85`, `PAE` `4.0–8.0 Å`, or `ipTM` `0.50–0.70`.
  - **Hard Red Flag**: Local `pLDDT < 70`, intra-pocket `PAE > 10.0 Å`, or essential complex `ipTM < 0.40` **while the positive control scores cleanly in the High Confidence band**.

## Dimension 3: Catalytic Geometry, Chemistry & Subcellular Topology Audit

1. **Catalytic Residue Conservation**: Across >=30 non-redundant clade orthologs (UniRef50/GTDB), core catalytic triad/dyad/metal-binding motifs `< 80%` conserved trigger a yellow flag; unexplained loss of catalytic residues triggers a red flag.
2. **Active-Site 3D Superposition RMSD**: Superpose predicted active site onto holo-PDB positive control in ChimeraX/PyMOL. Catalytic Cα RMSD `<= 1.5 Å` = consistent; `> 2.5 Å` or inverted catalytic side-chain orientation = geometric mismatch (relative to positive-control self-alignment).
3. **Steric Clash & Physicochemical Compatibility**: Rigid/local-flexible placement of substrate/cofactor from holo-PDB; heavy-atom clash `< 2.2 Å` without an obvious flexible loop, or severe polarity/hydrophobicity mismatch, is flagged as a physical conflict.
4. **Subcellular Localization & Topology**: Run `SignalP 6.0` + `DeepTMHMM` on both enzyme and putative substrate/partner. Consistent compartmental mismatch (e.g., cytoplasmic enzyme vs. secreted/periplasmic substrate in `>= 70%` of orthologs without a known export/carrier mechanism) is flagged as a topology paradox.

## Dimension 4: Independent Tool Cross-Verification (Gray-Zone Rule)

- **Mandatory Independent Tools**: `Foldseek` (PDB100 + AFDB50), `HHpred` (PDB_mmCIF70 + Pfam-A), and `UniProt`/`InterProScan` domain-boundary verification.
- **Gray-Zone Remote Homology Logic**:
  - **Standard Homology**: `HHpred Probability > 90%` and `Foldseek E-value < 1e-5` covering the catalytic core.
  - **Remote Twilight Zone**: If `HHpred`/`Foldseek` scores fall in the gray zone, do **not** automatically declare an artifact. Instead, quantify **(a) the fraction of unrelated generic folds (Rossmann, TIM barrel, generic α/β, or repeats) among Foldseek Top-20 hits**, and **(b) catalytic-core 3D geometry conservation**. High generic-fold dominance + poor active-site geometry = fold-convergence artifact.

## Dimension 5: Minimum-Cost "One-Veto" Wet-Lab Falsification Design

Every audit concludes with an undergraduate/first-year-grad executable experimental falsification blueprint containing:
1. Minimal heterologous expression/assay system;
2. Direct, unambiguous readout (EOP plaque assay, LC-MS/GC-MS mass shift, fluorometric kinetics);
3. Mandatory catalytic point-mutant negative control + experimental positive control;
4. Explicit anti-false-negative safeguards (alternative cofactor/donor testing, chaperone/operon co-expression, redox/anaerobic environment) and a strict one-veto falsification criterion.

---

## Composite Verdict Taxonomy

Every audited conjecture receives a **Primary Verdict** plus optional **Secondary Flag(s)**:

- **`[High Confidence · Wet-Lab Ready]`**: Dim 1 confirms novel blind spot + Dim 2 passes relative to positive control + Dim 3 has no geometric/topology hard conflict + Dim 4 confirms non-generic structural homology.
- **`[Prior-Art Warning · Literature/DB Overlap]`**: Dim 1 uncovers a clear prior-art paper or curated database entry (listed with exact PMID/DOI; any remaining narrow novelty increment is stated explicitly).
- **`[Suspected Artifact · Computational Counter-Evidence]`**: Dim 2 fails relative to positive control, **or** Dim 3 reveals hard catalytic/steric/topology failure, **or** Dim 4 demonstrates generic α/β fold convergence or assembly chimerism.
