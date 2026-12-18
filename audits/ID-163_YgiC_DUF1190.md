# Audit Report: ID-163 — Bacterial `YgiC`/`YjfC` Ligases Modifying Neighboring `DUF1190` Tails

- **Official Title**: *Bacterial ligases that attach spermidine to small peptides may also modify proteins encoded by neighboring genes*
- **Source URL**: https://conjectures.claude.com/genome-gazing/163 (`CATALOG I · CHAPTER VII · CONJECTURE XVII`)
- **Audit Date**: 2026-12-18 (Batch 1 Finalized — 5-Model AF3 Control Suite, SignalP 6.0 & DeepTMHMM2 Verified)
- **Final Primary Verdict**: **`[Novel Blind Spot · Sequence-Specific C-Term Threading vs. Paralog-Replicated Compartment Paradox]`**
- **Secondary Flag(s)**: `ΔSMGG Control Proves pair_ipTM (~0.83–0.84) Alone Is Insufficient; SMGG Strictly Drives GLY223.OXT Pocket Threading (5/5 → 0/5) | GGGG Short-Peptide Control Failed (3/5 N-Term Backward) | UniProt GO:0009279 + SignalP 6.0 + DeepTMHMM2 Triple-Corroborate Export Paradox Across YgiB & YjfM`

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
4. **2025 *NPJ Antimicrob Resist***. *A historical perspective on the multifunctional outer membrane channel protein TolC in Escherichia coli*. PMID: `39863731` | DOI: `10.1038/s44259-025-00078-3` (explicitly notes `YgiB` as a predicted outer-membrane lipoprotein).

**Boundary Verdict**: `YgiC`/`YjfC` small-peptide ligase activity (2023), `ygiBC` operon stress co-expression (2010), and `YgiB` outer-membrane lipoprotein annotation (`GO:0009279`, `PMID: 17309111`; `PMID: 39863731`) are published, but **`YgiB`/`YjfM` (`DUF1190`) C-terminal tail covalent modification by `YgiC`/`YjfC` is a genuine prior-art blind spot**.

### Dimension 2 & 3: Verified 5-Model AlphaFold 3 Complex Suite (All Distances Reported as 5-Model Range + `model_0` Representative)

| AF3 Run (All Include `+ ATP + Mg²⁺`, `has_clash = 0.0`) | `pair_ipTM(Enz, Sub)` (5-Model Range / `model_0`) | Catalytic Pose Convergence (`model_0..4`) | C-Term `OXT` → `ATP γ-P` (Range / `model_0`) | C-Term `OXT` → Catalytic `Arg` (Range / `model_0`) | Terminal 4-mer `pLDDT` (Range / `model_0`) | Audit Determination |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Full-Length `YgiC + YgiB(1–223)`** (`fold_..._18_28`) | `0.84` (`model_0`) | `C-TERM_IN_POCKET` (`model_0` verified) | `3.32 Å` (`B:GLY223.OXT` ↔ `C:ATP1.O2G`) | `2.76 Å` (`B:GLY223.O` ↔ `A:ARG100.NH1`) | `70.23–76.89` (`SMGG`, `model_0`) | **Active-Site Threading (`GGFG` 18.47–19.22 Å away)** |
| **Task (a): Mature `YgiC + YgiB(37–223)`** (`af3_a`) | `0.82–0.83` (`0.82`) | **`5/5` `C-TERM_IN_POCKET`** | **`2.21–3.33 Å`** (`3.33 Å`)* | **`2.69–3.07 Å`** (`2.87 Å`, `B:ARG100`) | `63.37–70.67` (`67.56–70.67`, `SMGG`) | **Signal-Peptide-Independent Threading (`GGFG` 17.49–18.69 Å away)** |
| **Task (b): Truncation `YgiC + YgiB(37–219, ΔSMGG)`** (`af3_b`) | **`0.83–0.84`** (`0.84`) | **`0/5` `NO_POCKET_INSERTION`** | **`32.16–35.05 Å`** (`35.01 Å`, `A:ARG183.OXT`) | **`32.99–39.11 Å`** (`39.11 Å`) | **`15.45–22.34`** (`15.55–21.24`, `TSSR`) | **Pocket Threading Abolished; Core `pair_ipTM` Persists!** |
| **Task (c): Paralog `YjfC (P33222) + YjfM (P39295)`** (`af3_c`) | `0.82–0.83` (`0.83`) | **`5/5` `C-TERM_IN_POCKET`** | **`2.53–3.43 Å`** (`3.42 Å`, `A:GLY212.OXT`) | **`2.04–2.94 Å`** (`2.21 Å`, `B:ARG101`)* | **`41.36–55.15`** (`43.76–53.55`, `HWGG`) | **5/5 Paralog Geometry Match, Low-Moderate `HWGG` `pLDDT`** |
| **Short-Peptide Proxy `YgiC + GGGG`** (`fold_..._18_29`) | `0.71–0.75` (`0.75`) | **`3/5` `N-TERM_BACKWARD`** (`model_0, 2, 3`); `2/5` `C-TERM` (`model_1, 4`) | `8.76–11.03 Å` in backward models (`11.03 Å` in `model_0`); `4.37–4.99 Å` in `model_1, 4` | `N1 → ATPγ = 2.63–4.12 Å` (`2.63 Å` in `model_0`) | `47.18–57.66` (`48.94–54.96`, `GGGG`) | **FAILED Short-Peptide Pose Control (Disqualified)** |

*\*Steric Boundary & Confidence Caveats*:
- **Crystal Active-Site Anchor (`PDB 7UKA`, Chain A, `YgiC`–`ADP` complex, 2.20 Å — verified from RCSB `7UKA.cif`)**: `A:GLU115.OE1 ↔ ADP401.O2A = 2.63 Å`, `A:ASP102.OD2 ↔ ADP401.O2A = 3.11 Å`, and `A:ARG100.NH2 ↔ ADP401.O3B = 5.82 Å`, experimentally anchoring the `ARG100/ASP102/GLU115` catalytic pocket used in all AF3 distance measurements above.
- `Task_a model_4` (`A:GLY187.OXT ↔ C:ATP1.O1G = 2.21 Å`) and `Task_c model_4` (`A:GLY212.OXT ↔ B:ARG101.NH2 = 2.04 Å`) sit at the very tight steric contact boundary (despite `has_clash = 0.0`).
- In `Task_c` (`YjfC + YjfM`), global `pTM` is `0.70–0.71` (reflecting the disordered N-terminal 1–48 signal/TM region of full-length `YjfM`), and the `HWGG` tail `pLDDT` (`41.36–55.15`, `model_0: 43.76–53.55`) is substantially lower than `YgiB`'s `SMGG` (`63.37–70.67`).
- AlphaFold Server enforces a 4-residue minimum per protein chain (`GGG` is rejected), and the `GGGG` 4-mer proxy failed pose validation (`3/5` N-terminal backward insertion including `model_0` at `G1.N → ATPγ = 2.63 Å`, `G4.OXT → ATPγ = 11.03 Å`, `pLDDT 47.18–57.66`). **`GGGG` is explicitly disqualified as a positive control.**

**Decisive Methodological Findings from the Control Suite**:
1. **`ΔSMGG` Dissects Core Interface Prior vs. Sequence-Specific Catalysis**: Deleting `SMGG` (`Task_b`) completely abolishes active-site insertion across all 5 models (`5/5 → 0/5`; C-term `OXT → ATPγ` jumps from `2.21–3.33 Å` to `32.16–35.05 Å`; closest `YgiB` atom to `ATPγ` retreats to `10.71–12.27 Å` at `A:GLN170.OE1`; terminal `pLDDT` collapses from `~69` to `~17`). **Crucially, however, `pair_ipTM(Enz, Sub)` remains `0.83–0.84`** (virtually unchanged from `0.82–0.84` in full-length/mature `YgiB`). Therefore, **`pair_ipTM ~0.83–0.84` alone is insufficient to establish catalytic binding** (it reflects a `SMGG`-independent globular-core interface or co-operon paired-MSA coevolution prior), whereas **catalytic-slot threading of `GLY223.OXT` is strictly `SMGG`-dependent**.
2. **Unambiguous Target Site (`SMGG` C-Terminus, NOT Internal `GGFG`)**: Both full-length `YgiB` and mature `YgiB(37–223)` place internal `GGFG` (`17.49–18.69 Å` in `Task_a`; `18.47–19.22 Å` in full-length) far from the ATP γ-phosphate, while threading the uncut C-terminal α-carboxylate (`GLY223.OXT` / `GLY187.OXT`) straight to `ATP γ-P` and `ARG100`, and `YjfC–YjfM` reproduces this C-terminal geometry (`5/5`, `GLY212.OXT` ↔ `ATP γ-P` / `ARG101`) albeit at lower `HWGG` `pLDDT`.

### Dimension 4: Triple-Corroborated Localization & Topology Audit (UniProt + SignalP 6.0 + DeepTMHMM2)

| Protein (UniProt) | UniProt Annotation & Literature | SignalP 6.0 (`Other`, Bacteria) | DeepTMHMM2 (`https://biolib.com/DTU/DeepTMHMM2/`) | Topological Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **`YgiC`** (`P0ADT5`, 386 aa) | Cytoplasmic ligase (`PF03738`; PDB `7UK8`/`7UKA`; AFDB `pLDDT 96.56`) | Cytoplasmic (no SP) | Cytoplasmic enzyme benchmark | **Cytoplasmic (`inside`)** |
| **`YgiB`** (`P0ADT2`, 223 aa, full-length) | `features: []` (no `SIGNAL`/`TRANSMEM`), **but GO CC already annotates `GO:0009279` (`C:cell outer membrane`, `IDA:EcoCyc`, `PMID: 17309111`)**; 2025 *TolC* review (`PMID: 39863731`) notes outer-membrane lipoprotein | **`LIPO(Sec/SPII) = 0.7867` + `SP(Sec/SPI) = 0.2067`** (`Other = 0.0064`), cleavage **`36\|37`** (`Prob 0.8261`, `LAGC` lipobox) | **`Globular + SP`**: `signal 1–36` (36 aa) → **`outside 37–223`** (187 aa), 0 TMR | **Triple-Corroborated Exported Lipoprotein** |
| **`YgiB(37–223)` & `ΔSMGG`** (mature) | Mature periplasmic/OM domain | — | **`Globular`**: `outside 1–187` / `outside 1–183` (0 TMR) | **No Internal TMH** |
| **`YjfC`** (`P33222`, 387 aa) | Cytoplasmic `YgiC` paralog (`PF03738`) | — | **`Globular`**: **`inside 1–387`** (0 TMR) | **Cytoplasmic (`inside`)** |
| **`YjfM`** (`P39295`, 212 aa) | `PF06693` (`DUF1190`); AFDB `pLDDT 69.12` | `Other = 0.5316` vs. **`LIPO(Sec/SPII) = 0.4683`** (borderline lipobox) | **`Alpha TM`** (Gram-neg IM `0.36` / OM `0.21`): `inside 1–38` → `TMhelix 39–48` → **`outside 49–212`** | **Paralog-Replicated Export / Outer-Side C-Term** |

**Mechanistic Synthesis (Compartment Paradox & Competing Hypotheses)**: UniProt `GO:0009279` (`IDA:EcoCyc`) and the 2025 *TolC* review already flagged `YgiB` as an outer-membrane lipoprotein; SignalP 6.0 and DeepTMHMM2 independently corroborate the exact `36|37` (`LAGC`) export boundary in `YgiB` and reveal the same cytoplasmic-enzyme (`YjfC`, `inside 1–387`) vs. outer-side-substrate (`YjfM`, `outside 49–212`) split in the paralog pair. Two competing biological models remain open and must be separated experimentally:
1. **True Compartment Isolation (False-Positive In Vivo Reaction)**: Sec/SPII export sequesters mature `YgiB` (and `YjfM` C-terminus) away from cytoplasmic ATP-dependent `YgiC`/`YjfC`, explaining why single-spermidine adducts were absent across all 5 native *E. coli* proteomics datasets.
2. **Pre-Translocation Cytoplasmic Modification**: `YgiC` transiently modifies unfolded **`pre-YgiB`** in the cytoplasm prior to Sec translocation (or under *tolC*/envelope stress when secretion stalls).

### Dimension 5: Minimum-Cost "One-Veto" Wet-Lab Falsification Design

- **Minimal System**: Co-express His-`YgiB` (test **both full-length `1–223` and cytoplasmically retained `ΔSP(1–36)`**) + untagged `YgiC` in *E. coli* BL21(DE3), alongside in vitro assays with purified `YgiC` (`7UK8` protocol) against synthetic `YgiB` **`SMGG`-terminated** 15-mer and `GGFG`-terminated peptides.
- **Direct Readout**: **MALDI-TOF / ESI-MS** intact protein & C-terminal peptide mass shift (positive control: `YgiC` + `GGG` tripeptide + `ATP` + `Mg²⁺` + spermidine).
- **Hard Negative Control**: Catalytic mutant `YgiC` (`D102A/E115A`) + C-terminal **`ΔC4` (`ΔSMGG`)** and `ΔC28` `YgiB` truncations.
- **Anti-False-Negative Safeguard**: Testing full-length vs. `ΔSP(1–36)` directly separates **intrinsic catalytic competence** from **Sec/SPII compartment isolation** (and tests whether `pre-YgiB` is modified before export).
- **One-Veto Criterion**: If the `GGG` positive control yields clear spermidine ligation while neither cytoplasmically trapped `ΔSP-YgiB` nor `SMGG`/`GGFG` synthetic peptides show any `YgiC`-dependent mass shift, the direct-substrate hypothesis is falsified.
