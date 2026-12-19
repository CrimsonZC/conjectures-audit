# Evidence Figures, Web-Server Screenshots & Verification Logs (`evidence/`)

This folder archives the primary verification figures, web-server screenshots, and end-to-end script logs supporting Priority Batch 1 (`ID-317` and `ID-163`). Raw multi-megabyte AlphaFold Server `.zip` archives (`fold_*.zip`, ~30 MB total due to `.a3m` MSAs) are attached as release assets under the `v1.0-batch1` GitHub Release / Zenodo archive.

## Priority Batch 1 (Verified — 2026-12-18)

### `ID-317` (Thoeris Bacterial `HET` — `A0ABV7GLV8`)
- `[VERIFIED]` `ID-317_AF3_A0ABV7GLV8.png` — 2-panel figure generated directly from `fold_2026_12_18_18_27.zip` + `7NAK.cif.gz` + `7UXU.cif.gz`: 5-residue (`CA+CB`) proper Kabsch superposition (`0.558 Å` vs `7NAK`, `0.816 Å` vs `7UXU`, `det(R) = +1.000000`) and full-length `A0ABV7GLV8` `pLDDT` profile (`pTM = 0.91`, mean `pLDDT = 93.06`, overhang `180–186` mean `93.62`).
- `[VERIFIED]` `ID-317_Kabsch_7NAK_7UXU.log` — End-to-end stdout from `scripts/verify_id317_kabsch.py --het ...` (18/18 Euclidean triangle-inequality PASS; `R180` 6-residue pairing remains `PENDING_MANUAL_CHECK`).
- `[VERIFIED]` `ID-317_Foldseek_AFDB50_Top20.jpg` — Foldseek Web (`AFDB50 v6`, 20/20 `HET`, `Prob = 1.00`).
- `[VERIFIED]` `ID-317_Foldseek_PDB100.png` — Foldseek Web (`PDB100 20240101`, 3 hits, 0/3 TIR).
- `[VERIFIED]` `ID-317_HHpred_Hitlist.png` & `ID-317_HHpred_Alignment.png` — HHpred (`Job ID: 3532592`, `PDB_mmCIF70_4_Nov` + `Pfam-A`): `PF06985.18` `99.3%` (`Q 172..186 = LEREDWVSRTWTYQE`, ending `E186↔E148`), `PF26639.1` `98.48%`, 0 PDB hits.

### `ID-163` (`YgiC` `P0ADT5` + `YgiB` `P0ADT2` / `YjfC` `P33222` + `YjfM` `P39295`)
- `[VERIFIED]` `ID-163_AF3_Control_Suite.png` — 2-panel figure generated directly from all 5 AlphaFold Server `.zip` archives (`fold_2026_12_18_18_28.zip`, `fold_confirm_and_submit_job.zip`, `fold_id163_b_ygic_ygib_dsmgg.zip`, `fold_id163_c_yjfc_yjfm.zip`, `fold_2026_12_18_18_29.zip`), comparing per-model `OXT → ATPγ` insertion distances and exposing the `ΔSMGG` `pair_ipTM` trap (`0.83–0.84` despite `0/5` pocket insertion).
- `[VERIFIED]` `ID-163_AF3_5model_audit.log` — End-to-end stdout from `scripts/parse_id163_af3.py` across all 25 models (5 runs × 5 models).
- `[VERIFIED]` `ID-163_7UKA_anchors.log` — End-to-end stdout from `scripts/verify_id163_7uka.py` on RCSB PDB `7UKA` (`GLU115.OE1 ↔ ADP401.O2A = 2.63 Å`, `ASP102.OD2 ↔ ADP401.O2A = 3.11 Å`, `ARG100.NH2 ↔ ADP401.O3B = 5.82 Å`).
- `[VERIFIED]` `ID-163_SignalP6.png` — SignalP 6.0 (`Other`) for `P0ADT2` (`YgiB`: `Sec/SPII = 0.7867 + SP = 0.2067`, cleavage `36|37`) and `P39295` (`YjfM`: `Sec/SPII = 0.4683`).
- `[VERIFIED]` `ID-163_DeepTMHMM2_YgiB_plot.png` & `deeptmhmm2.zip` — DeepTMHMM2 (`https://biolib.com/DTU/DeepTMHMM2/`) topology plot and raw BioLib output archive (`YgiB` full-length `Globular + SP`, signal `1–36`, outside `37–223`).

## Priority Batch 2 (Pending — Requires Fetching Sequences from NCBI Assemblies)

### `ID-280` (Bacterial `PurZ` Cassette — `GCA_002356515.1` / `GCF_900110585.1`)
- `[PENDING]` `ID-280_DefenseFinder_GCF900110585.png`
- `[PENDING]` `ID-280_AF3_PurZ_dGMP.png`
- `[PENDING]` `ID-280_DeepTMHMM_dCTPdeam.png`

### `ID-139` (Acidobacteria EGF *O*-Glucosylation — `JBDTZG010000109.1`)
- `[PENDING]` `ID-139_SignalP_DeepTMHMM.png`
- `[PENDING]` `ID-139_ChimeraX_4WLG.png`
- `[PENDING]` `ID-139_Foldseek_GT8.png`

### `ID-275` (Bacterial `U32` Sterol Bypass — `OY782497.1`)
- `[PENDING]` `ID-275_AF3_U32_vs_P45527.png`
- `[PENDING]` `ID-275_Operon_UbiT_SCP2.png`
- `[PENDING]` `ID-275_Foldseek_U32.png`
