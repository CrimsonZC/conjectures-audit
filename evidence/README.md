# Evidence Screenshot & Raw-Run Archive Checklist

Save manual web-server verification screenshots and raw archive summaries into this `evidence/` folder using the filenames below, then keep all `PENDING_MANUAL_CHECK` cells in `audits/` synchronized.

## Priority Batch 1 (Finalized — 2026-12-18)

### `ID-317` (Thoeris Bacterial `HET` — `A0ABV7GLV8`)
- `[COMPUTED · PENDING_UPLOAD]` `ID-317_AF3_A0ABV7GLV8.png` / `fold_2026_12_18_18_27.zip` — AlphaFold 3 Server full-length `A0ABV7GLV8` (486 aa; `pTM = 0.91`, full mean `pLDDT = 93.06`, overhang `180–186` `pLDDT = 93.62`, `PAE = 1.51 Å`).
- `[COMPUTED · PENDING_UPLOAD]` `ID-317_Foldseek_Top20.png` — Foldseek Web (`AFDB50 v6` 20/20 `HET`, `Prob = 1.00`; `PDB100 20240101` 3 hits, 0/3 TIR).
- `[COMPUTED · PENDING_UPLOAD]` `ID-317_HHpred_PDB70.png` — HHpred (`Job ID: 3532592`, `PDB_mmCIF70_4_Nov` + `Pfam-A`): `PF06985.18` `99.3%` (`Q 110–186`, `172..186 = LEREDWVSRTWTYQE`, ending `E186↔E148`), `PF26639.1` `98.48%`, 0 PDB hits.
- `[COMPUTED · PENDING_UPLOAD]` `ID-317_Kabsch_7NAK_7UXU.log` — Python Kabsch 5-residue (`S/Y(H)/D/W/E`) `Cα` & `Cα+Cβ` (10-atom) superposition against `7NAK.cif` and `7UXU.cif` (`det(R) = +1.000000`, 18/18 triangle-inequality PASS; 6-residue `R180` pairing remains `PENDING_MANUAL_CHECK`).

### `ID-163` (`YgiC` `P0ADT5` + `YgiB` `P0ADT2` / `YjfC` `P33222` + `YjfM` `P39295`)
- `[COMPUTED · PENDING_UPLOAD]` `fold_2026_12_18_18_28.zip` — AF3 full-length `YgiC + YgiB(1–223) + ATP + Mg2+` (`pair_ipTM = 0.84`, `GLY223.OXT → ATPγ = 3.32 Å`).
- `[COMPUTED · PENDING_UPLOAD]` `fold_2026_12_18_18_29.zip` — AF3 short-peptide control `YgiC + GGGG + ATP + Mg2+` (all 5 models audited; disqualified due to `3/5` N-term backward insertion & low `pLDDT 47.2–57.7`).
- `[COMPUTED · PENDING_UPLOAD]` `fold_confirm_and_submit_job.zip` (Task a) — AF3 mature `YgiC + YgiB(37–223) + ATP + Mg2+` (`5/5` `C-TERM_IN_POCKET`, `OXT → ATPγ = 2.21–3.33 Å`, `pair_ipTM = 0.82–0.83`).
- `[COMPUTED · PENDING_UPLOAD]` `fold_id163_b_ygic_ygib_dsmgg.zip` (Task b) — AF3 truncation negative control `YgiC + YgiB(37–219, ΔSMGG) + ATP + Mg2+` (`0/5` insertion, `OXT → ATPγ = 32.16–35.05 Å`, `TSSR pLDDT = 15.45–22.34`, while core `pair_ipTM = 0.83–0.84` persists).
- `[COMPUTED · PENDING_UPLOAD]` `fold_id163_c_yjfc_yjfm.zip` (Task c) — AF3 paralog `YjfC + YjfM + ATP + Mg2+` (`5/5` `C-TERM_IN_POCKET`, `OXT → ATPγ = 2.53–3.43 Å`, `OXT → ARG101 = 2.04–2.94 Å`, `HWGG pLDDT = 41.36–55.15`).
- `[COMPUTED · PENDING_UPLOAD]` `ID-163_SignalP6.png` — SignalP 6.0 (`Other`) for `P0ADT2` (`YgiB`: `Sec/SPII = 0.7867 + SP = 0.2067`, cleavage `36|37`) and `P39295` (`YjfM`: `Sec/SPII = 0.4683`).
- `[COMPUTED · PENDING_UPLOAD]` `deeptmhmm2.zip` (`https://biolib.com/DTU/DeepTMHMM2/`) — DeepTMHMM2 for `YgiB` full-length (`Globular + SP`, `signal 1–36`, `outside 37–223`), mature `YgiB(37–223)` / `ΔSMGG` (`Globular outside`), `YjfC` (`Globular inside 1–387`), and `YjfM` (`Alpha TM`, `inside 1–38`, `TMhelix 39–48`, `outside 49–212`).

## Priority Batch 2 (Pending — Requires Fetching Sequences from NCBI Assemblies)

### `ID-280` (Bacterial `PurZ` Cassette — `GCA_002356515.1` / `GCF_900110585.1`)
- `[PENDING]` `ID-280_DefenseFinder_GCF900110585.png` — DefenseFinder Web `Systems table` & `HMMER table` for *Aquisalimonas asiatica* (`GCF_900110585.1`).
- `[PENDING]` `ID-280_AF3_PurZ_dGMP.png` — AlphaFold Server *M. loti* PurZ-like + `ATP`/`GTP` + `dGMP` + `Mg2+` vs. `6FM1` positive control (min heavy-atom clash distance).
- `[PENDING]` `ID-280_DeepTMHMM_dCTPdeam.png` — DeepTMHMM2 (`https://biolib.com/DTU/DeepTMHMM2/`) topology of the inactive `dCTP` deaminase membrane protein.

### `ID-139` (Acidobacteria EGF *O*-Glucosylation — `JBDTZG010000109.1`)
- `[PENDING]` `ID-139_SignalP_DeepTMHMM.png` — `SignalP 6.0` & `DeepTMHMM2` for all 4 cassette proteins (`POGLUT1`-like, `GXYLT`-like, `XXYLT1`-like, EGF repeat).
- `[PENDING]` `ID-139_ChimeraX_4WLG.png` — ColabFold `XXYLT1`-like & `POGLUT1`-like active-site superposition onto `4WLG` and `5F84`.
- `[PENDING]` `ID-139_Foldseek_GT8.png` — Foldseek Web Top-20 ranking of animal `XXYLT1` vs. generic bacterial GT8 enzymes.

### `ID-275` (Bacterial `U32` Sterol Bypass — `OY782497.1`)
- `[PENDING]` `ID-275_AF3_U32_vs_P45527.png` — ColabFold/AF3 `OY782497.1` `U32` superposed onto *E. coli* `UbiU` (`AF-P45527-F1`, pLDDT 94.19).
- `[PENDING]` `ID-275_Operon_UbiT_SCP2.png` — NCBI/InterPro neighborhood check of `OY782497.1` for adjacent `UbiV`-like partner and **`UbiT`/`SCP2`-like hydrophobic lipid-carrier chaperone**.
- `[PENDING]` `ID-275_Foldseek_U32.png` — Foldseek Web Top-20 hits distinguishing `UbiU`/`UbiV` (ubiquinone) vs. `RlhA` (rRNA) affinity.
