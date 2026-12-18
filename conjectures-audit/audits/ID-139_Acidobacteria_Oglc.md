# Audit Report: ID-139 — Acidobacteria EGF-Repeat *O*-Glucosylation Cassette

- **Official Title**: *Xylose-extended O-glucosylation of EGF repeats, described only in animals, may also occur in acidobacteria*
- **Source URL**: https://conjectures.claude.com/genome-gazing/139 (`CATALOG I · CHAPTER VII · CONJECTURE XIV`)
- **Audit Date**: 2026-12-18
- **Provisional Primary Verdict**: `Provisional: Novel Blind Spot (Pending Pocket Superposition & Topology)`
- **Secondary Flag(s)**: `Contig-End Read Conflict (201 nt) | Bacterial GT8 False-Ortholog Risk`

---

## Section A: Limitations Already Disclosed by Anthropic (Archived Only — Not Counted as Independent Findings)

- Best sequence hits do not establish orthology (GT8 contains numerous bacterial glycosyltransferases); only 1 of 2 branch-support metrics supported the bacterial–animal XXYLT1 clade.
- Most read pairs at the truncated gene end contradict the last 201 nucleotides of contig `JBDTZG010000109.1` (assembly chimerism not fully excluded).
- Gene clustering does not prove EGF glycosylation; two myxobacterial `POGLUT1`-like domains outside `UBA5704` lack the catalytic aspartate; AU topology test failed to reject bacterial placement outside animals (P = 0.106).

---

## Section B: New Independent Audit Evidence

### Dimension 1: Prior-Art & Database Check (Executed 2026-12-18)

| Database | Exact Query | Hit Count | Key Determination |
| :--- | :--- | :---: | :--- |
| EuropePMC | `("XXYLT1" OR "GXYLT" OR "POGLUT1") AND ("bacteria" OR "prokaryote" OR "Acidobacteria")` | 90 | Heterologous expression / reviews only; **0** papers report endogenous bacterial 3-enzyme EGF glycosylation |
| EuropePMC | `"O-glucosylation" AND ("EGF" OR "GT90" OR "GT8") AND ("bacteria" OR "bacterial")` | 38 | **0** papers report bacterial xylose-extended *O*-glucosylation of EGF repeats |
| EuropePMC | `"UBA5704" OR "DASYKS01"` | 19 | Metagenome/BGC catalogs only; **0** mention Notch/EGF glycosylation cassettes |

**Closest Verified Prior-Art References**:
1. **2026 *PNAS Nexus***. *Crystal structure of epidermal growth factor domain-specific O-linked N-acetylglucosamine transferase reveals a conserved N-R-R constellation for uridine diphosphate recognition in the GT61 family*. PMID: `42058885` | DOI: `10.1093/pnasnexus/pgag115` (PDB `9WJK`).
2. **2026 *Microb Genom***. *Global biosynthetic potential of the phylum Acidobacteriota*. PMID: `43062893` | DOI: `10.1099/mgen.0.001877`.
3. **2026 *Int J Mol Sci***. *Distinct O-Linked Glycosylation Systems in Signaling and Immune Regulation*. PMID: `42278642` | DOI: `10.3390/ijms27115119`.
4. **2025 *Nagoya J Med Sci***. *XXYLT1 inhibits NOTCH1 activation in Jurkat cells while promoting cell proliferation*. PMID: `41140820` | DOI: `10.18999/nagjms.87.3.431`.

**Boundary Verdict**: **Genuine prior-art blind spot (0 collisions)**. No published study has reported an animal-type EGF *O*-glucosylation 3-enzyme cassette in Acidobacteria (`UBA5704`).

### Dimension 2 & 3: Local Confidence, Active-Site Geometry & Topology (Positive-Control Calibrated)

| Metric | Target (`GCA_040005235.1` / `JBDTZG010000109.1`) | Positive Control (`4WLG` XXYLT1 / `5F84` POGLUT1) | Notes |
| :--- | :---: | :---: | :--- |
| `DxD` & Donor Pocket `pLDDT` / `PAE` | `PENDING_MANUAL_CHECK` | `PENDING_MANUAL_CHECK` | ColabFold on bacterial `XXYLT1`-like & `POGLUT1`-like |
| Active-Site Cα RMSD vs. `4WLG` / `5F84` (Å) | `PENDING_MANUAL_CHECK` | `0.00` (self) | Verify `D225/D227/L327/Q330/H382` geometry |
| `SignalP 6.0` / `DeepTMHMM` (all 4 cassette proteins) | `PENDING_MANUAL_CHECK` | ER-lumenal (eukaryotic) | EGF disulfide folding requires oxidizing periplasm/export |

### Dimension 4: Verified PDB Positive-Control Anchors & Independent Cross-Checks

- **Verified Positive-Control Crystals (RCSB PDB)**:
  - `5L0R` (2017, 1.50 Å): Human `POGLUT1` + Notch1 EGF12 + UDP (`CA`, `NAG`).
  - `5F84` (2016, 2.50 Å): *Drosophila* `Poglut1` (`Rumi`) + glucosylated EGF product + UDP (`BGC`).
  - `4WLG` (2015, 3.00 Å): Mouse `XXYLT1` apo form.
  - `9WJK` (2026, 1.80 Å): Mouse `EOGT`–UDP complex.
- **Foldseek Web Top-20 (Animal XXYLT1 vs. Generic Bacterial GT8 Ranking)**: `PENDING_MANUAL_CHECK`.
- **HHpred Probability**: `PENDING_MANUAL_CHECK`.

### Dimension 5: Minimum-Cost "One-Veto" Wet-Lab Falsification Design

- **Minimal System**: Synthesize the acidobacterial `POGLUT1`-like and `XXYLT1`-like genes; express and purify in *E. coli* (use oxidizing SHuffle strain for folded EGF12 substrate so disulfide bonds form properly). Positive controls: human `POGLUT1` (`5L0R`) / mouse `XXYLT1` (`4WLG`).
- **Direct Readout**: In vitro incubation with `UDP-Glc` (for `POGLUT1`-like) or `UDP-Xyl` + `Glc-O-EGF12` (for `XXYLT1`-like), measured by **intact-protein LC-MS** (+162 Da Glc / +132 Da Xyl mass shift).
- **Hard Negative Control**: Catalytic `DxD`→`AxA` mutant (`D225A/D227A` equivalent) + no-donor control.
- **Anti-False-Negative Safeguards**: Test both **`Mn2+` and `Mg2+`** divalent cations, plus both human Notch1 EGF12 and the cognate bacterial EGF repeat from `JBDTZG010000109.1`.
- **One-Veto Criterion**: If soluble acidobacterial enzymes show zero +162/+132 Da transfer onto both Notch1 EGF12 and cognate bacterial EGF repeats under conditions where animal positive controls are active (or act only on non-EGF generic sugar acceptors), the cross-domain EGF *O*-glucosylation claim is falsified.
