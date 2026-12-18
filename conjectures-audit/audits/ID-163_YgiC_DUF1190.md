# Audit Report: ID-163 — Bacterial `YgiC`/`YjfC` Ligases Modifying Neighboring `DUF1190` Tails

- **Official Title**: *Bacterial ligases that attach spermidine to small peptides may also modify proteins encoded by neighboring genes*
- **Source URL**: https://conjectures.claude.com/genome-gazing/163 (`CATALOG I · CHAPTER VII · CONJECTURE XVII`)
- **Audit Date**: 2026-12-18
- **Provisional Primary Verdict**: `Provisional: Novel Blind Spot (Pending Complex Docking & Topology)`
- **Secondary Flag(s)**: `Ligase Crystal (7UK8/7UKA) & Small-Peptide Activity Known (2023) | Internal GG(F/Y)G Position Anomaly in E. coli`

---

## Section A: Limitations Already Disclosed by Anthropic (Archived Only — Not Counted as Independent Findings)

- Partner co-occurrence does not prove covalent catalysis (tails could bind non-covalently); 6/7 genera with putative inactive ligases still retain tails (sample too small to test degeneration).
- In most tested genera, tailed partner proteins are predicted to be secreted or membrane-anchored, potentially inaccessible to a cytoplasmic ligase.
- Observed MS mass shifts do not prove `YgiC` catalysis; single-spermidine modification (what `YgiC` makes in vitro) was absent across all 5 `YgiB` proteomics datasets.

---

## Section B: New Independent Audit Evidence

### Dimension 1: Prior-Art & Database Check (Executed 2026-12-18)

| Database | Exact Query | Hit Count | Key Determination |
| :--- | :--- | :---: | :--- |
| EuropePMC | `("YgiC" OR "YjfC") AND ("spermidine" OR "glutathionylspermidine" OR "ligase")` | 24 | **Enzyme prior art**: 2023 *Biochemistry* proved peptide–spermidine ligase activity & solved `7UK8`/`7UKA` |
| EuropePMC | `("YgiB" OR "YjfM" OR "DUF1190") AND ("YgiC" OR "YjfC" OR "spermidine")` | 19 | Reports *E. coli* `tolC` stress co-regulation of `ygiBC`, **0** papers report `YgiC` modifying `YgiB`/`YjfM` |
| EuropePMC | `("YgiB" OR "YjfM" OR "DUF1190") AND ("Escherichia coli" OR "bacteria")` | 49 | **0** papers report covalent C-terminal polyamine modification of `DUF1190` |

**Closest Verified Prior-Art References**:
1. **2023 *Biochemistry***. *Escherichia coli YgiC and YjfC Possess Peptide-Spermidine Ligase Activity*. PMID: `36745518` | DOI: `10.1021/acs.biochem.2c00592` (solved PDB `7UK8`/`7UKA`; native protein substrate remained unknown).
2. **2012 *Int J Biochem Mol Biol***. *Comparison of the functions of glutathionylspermidine synthetase/amidase from E. coli and its predicted homologues YgiC and YjfC*. PMID: `23097746`.
3. **2010 *Mol Microbiol***. *Metabolic shutdown in Escherichia coli cells lacking the outer membrane channel TolC*. PMID: `20545840` | DOI: `10.1111/j.1365-2958.2010.07245.x`.
4. **2025 *NPJ Antimicrob Resist***. *A historical perspective on the multifunctional outer membrane channel protein TolC in Escherichia coli*. PMID: `39863731` | DOI: `10.1038/s44259-025-00078-3`.

**Boundary Verdict**: `YgiC`/`YjfC` small-peptide ligase activity (2023) and `ygiBC` operon stress co-expression (2010) are published, but **`YgiB`/`YjfM` (`DUF1190`) C-terminal tail covalent modification by `YgiC`/`YjfC` is a genuine prior-art blind spot**.

### Dimension 2 & 3: Complex Docking & Subcellular Topology (Positive-Control Calibrated)

| Metric | Target (`P0ADT5` YgiC + `P0ADT2` YgiB) | Positive Control (`P0ADT5` + `GGG` peptide / `2IOA` Gss) | Notes |
| :--- | :---: | :---: | :--- |
| Complex `ipTM` (with `ATP` + `Mg2+`) | `PENDING_MANUAL_CHECK` | `PENDING_MANUAL_CHECK` | AlphaFold Server |
| Tail-to-Pocket Min Distance (`R100/D102/E115`) (Å) | `PENDING_MANUAL_CHECK` | `PENDING_MANUAL_CHECK` | Check both terminal `SMGG` and internal `GGFG` |
| `SignalP 6.0` / `DeepTMHMM` (`P0ADT2`, `P39295`) | `PENDING_MANUAL_CHECK` | N/A | Verify hidden signal peptide / TM anchor |

### Dimension 4: Independent UniProt / AFDB / PDB Verification

- **`YgiC` (`P0ADT5`, *E. coli* K-12, 386 aa, Swiss-Prot)**: `PF03738`; AFDB `AF-P0ADT5-F1` global pLDDT **96.56**; verified crystal structures **PDB `7UK8`** (2023, 1.85 Å, apo) and **PDB `7UKA`** (2023, 2.20 Å, ADP complex); positive-control homolog **PDB `2IOA`** (2006, 2.80 Å, *E. coli* `Gss` + `ADP` + `MG` + phosphinate inhibitor).
- **`YgiB` (`P0ADT2`, 223 aa) & `YjfM` (`P39295`, 212 aa) Independent Sequence Check**:
  - Both carry `PF06693` (`DUF1190`), have **no UniProt-annotated Signal or Transmembrane features (`Features: []`)**, and have AFDB models (`AF-P0ADT2-F1` global pLDDT **75.56**; `AF-P39295-F1` **69.12**).
  - **C-Terminal Motif Position Note**: `P0ADT2` C-term 35 aa = `ATTTTVTRGGFGESVAKQSTMQRSATGTSSRSMGG` (`GGFG` sits 24–27 aa upstream; terminal residues are `SMGG`). `P39295` C-term 35 aa = `KKESYSSGGFTTKKASTVSRGGYGRSSSARGHWGG` (`GGYG` sits 12–15 aa upstream; terminal residues are `HWGG`). Any C-terminal carboxylate ligation model must test whether `YgiC` acts directly on terminal `GG` or requires prior proteolytic cleavage (e.g., by `Tsp`) to expose `GG(F/Y)G`.

### Dimension 5: Minimum-Cost "One-Veto" Wet-Lab Falsification Design

- **Minimal System**: Co-express His-`YgiB` + untagged `YgiC` in *E. coli* BL21(DE3), plus in vitro assays with purified `YgiC` (`7UK8` protocol) against full-length recombinant `YgiB` and synthetic `YgiB` C-terminal 15-mer & `GGFG`-terminated peptides.
- **Direct Readout**: **MALDI-TOF / ESI-MS** intact protein & C-terminal peptide mass shift (positive control: `YgiC` + `GGG` tripeptide + `ATP` + `Mg2+` + spermidine).
- **Hard Negative Control**: Catalytic mutant `YgiC` (`D102A/E115A`) + C-terminally truncated `YgiB` (`ΔC15` / `ΔC28`).
- **Anti-False-Negative Safeguards**: Test both intact `SMGG`-terminated and `GGFG`-exposed C-terminal peptides, and include intracellular co-expression pull-down + MS (to capture any unknown cellular diacid co-substrate producing the 243.158 Da repeat).
- **One-Veto Criterion**: If the positive control (`GGG`) yields clear spermidine ligation while neither full-length `YgiB` (in vivo pull-down or in vitro) nor synthetic C-terminal peptides show any `YgiC`-dependent mass shift, the direct-substrate hypothesis is falsified.
