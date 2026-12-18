# Evidence Screenshot Archive Checklist

Save your manual web-server verification screenshots into this `evidence/` folder using the exact filenames below, then backfill the corresponding `PENDING_MANUAL_CHECK` cells in `audits/`.

## Priority Batch 1 (Fastest — Existing UniProt IDs)

### `ID-317` (Thoeris Bacterial `HET` — `A0ABV7GLV8`)
- `ID-317_ColabFold_A0ABV7GLV8.png` — ColabFold/AF3 `pLDDT` & `PAE` plot for full-length `A0ABV7GLV8` (486 aa), highlighting aa 40–179 vs. aa 180–186 (`R180/W182/E186`).
- `ID-317_Foldseek_Top20.png` — Foldseek Web (`PDB100` + `AFDB50`) Top-20 hits table showing TIR NADase vs. generic α/β fold count.
- `ID-317_HHpred_PDB70.png` — HHpred (`PDB_mmCIF70` + `Pfam-A`) hit table showing `7NAK`/TIR probability and whether alignment covers `E186`.
- `ID-317_ChimeraX_7NAK.png` — 6-residue catalytic-site superposition of `A0ABV7GLV8` onto `7NAK` (plus `AbTir` vs. `7NAK` positive control).

### `ID-163` (`YgiC` `P0ADT5` + `YgiB` `P0ADT2`)
- `ID-163_AF3_YgiC_YgiB.png` — AlphaFold Server `P0ADT5` + `P0ADT2` + `ATP` + `Mg2+` complex (`ipTM` + C-term tail distance to `R100/D102/E115`), alongside positive control (`P0ADT5` + `GGG` or `2IOA`).
- `ID-163_SignalP_DeepTMHMM.png` — `SignalP 6.0` & `DeepTMHMM` output for `P0ADT2` (`YgiB`) and `P39295` (`YjfM`).

## Priority Batch 2 (Requires Fetching Sequences from NCBI Assemblies)

### `ID-280` (Bacterial `PurZ` Cassette — `GCA_002356515.1` / `GCF_900110585.1`)
- `ID-280_DefenseFinder_GCF900110585.png` — DefenseFinder Web `Systems table` & `HMMER table` for *Aquisalimonas asiatica* (`GCF_900110585.1`).
- `ID-280_AF3_PurZ_dGMP.png` — AlphaFold Server *M. loti* PurZ-like + `ATP`/`GTP` + `dGMP` + `Mg2+` vs. `6FM1` positive control (min heavy-atom clash distance).
- `ID-280_DeepTMHMM_dCTPdeam.png` — DeepTMHMM topology of the inactive `dCTP` deaminase membrane protein.

### `ID-139` (Acidobacteria EGF *O*-Glucosylation — `JBDTZG010000109.1`)
- `ID-139_SignalP_DeepTMHMM.png` — `SignalP 6.0` & `DeepTMHMM` for all 4 cassette proteins (`POGLUT1`-like, `GXYLT`-like, `XXYLT1`-like, EGF repeat).
- `ID-139_ChimeraX_4WLG.png` — ColabFold `XXYLT1`-like & `POGLUT1`-like active-site superposition onto `4WLG` and `5F84`.
- `ID-139_Foldseek_GT8.png` — Foldseek Web Top-20 ranking of animal `XXYLT1` vs. generic bacterial GT8 enzymes.

### `ID-275` (Bacterial `U32` Sterol Bypass — `OY782497.1`)
- `ID-275_AF3_U32_vs_P45527.png` — ColabFold/AF3 `OY782497.1` `U32` superposed onto *E. coli* `UbiU` (`AF-P45527-F1`, pLDDT 94.19).
- `ID-275_Operon_UbiT_SCP2.png` — NCBI/InterPro neighborhood check of `OY782497.1` for adjacent `UbiV`-like partner and **`UbiT`/`SCP2`-like hydrophobic lipid-carrier chaperone**.
- `ID-275_Foldseek_U32.png` — Foldseek Web Top-20 hits distinguishing `UbiU`/`UbiV` (ubiquinone) vs. `RlhA` (rRNA) affinity.
