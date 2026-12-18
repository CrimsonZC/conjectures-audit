# Reproducibility Scripts (`scripts/`)

Dependencies: **Python 3.9+** standard library (`parse_id163_af3.py`, `verify_id163_7uka.py`) and **`numpy`** (`verify_id317_kabsch.py` only; no BioPython/ChimeraX required). By default, `--download-pdb` caches downloaded `.cif.gz` files in your system temporary directory so the repository stays clean.

## 1. `verify_id317_kabsch.py` (`ID-317`: Bacterial `HET` vs. `7NAK` / `7UXU`)
Computes 5-residue (`CA`) and 10-atom (`CA+CB`) proper Kabsch superpositions (`det(R) = +1.000000`), side-chain `CA->CB` tilt angles, internal `S/D/W/E` distance matrices, and an automated Euclidean triangle inequality check (6 edges in control-only mode; 18 edges across all 3 pairs when `--het` is provided).

```bash
# Positive-control self-check (auto-downloads 7NAK & 7UXU from RCSB PDB)
python3 scripts/verify_id317_kabsch.py --download-pdb

# Full check including your AlphaFold Server model_0.cif for A0ABV7GLV8
python3 scripts/verify_id317_kabsch.py --het path/to/fold_2026_12_18_18_27_model_0.cif --download-pdb
```

Expected verified outputs:
- `7UXU -> 7NAK` positive control: `0.450 Å` (`CA`) / `0.471 Å` (`CA+CB`), `det(R) = +1.000000`
- `A0ABV7GLV8 -> 7NAK`: `0.558 Å` (`CA`) / `0.600 Å` (`CA+CB`), `det(R) = +1.000000`
- `A0ABV7GLV8 -> 7UXU`: `0.816 Å` (`CA`) / `0.852 Å` (`CA+CB`), `det(R) = +1.000000`

## 2. `parse_id163_af3.py` (`ID-163`: `YgiC/YjfC` + `YgiB/YjfM/GGGG` AF3 Control Suite)
Parses all 5 models (`model_0..4`) directly from AlphaFold Server `.zip` archives (or extracted directories), reporting `pTM`, `ipTM`, `ranking_score`, `pair_ipTM`, `has_clash`, `C-term OXT -> ATP γ-phosphate oxygens (O1G-O3G)`, `N-term N -> ATPg` (auto-flagging `N-TERM_BACKWARD` poses), catalytic `ARG100/ARG101` distances (`OXT->ARG` and `ARG->ATPg`), C-terminal `pLDDT`, and internal `GGFG` distance (reported in local input-construct numbering; e.g., `125-128` in mature `YgiB(37-223)` corresponds to full-length `161-164`).

```bash
python3 scripts/parse_id163_af3.py fold_task_a.zip fold_task_b.zip fold_task_c.zip
```

## 3. `verify_id163_7uka.py` (`ID-163`: Experimental `7UKA` ADP-Bound Active-Site Anchors)
Verifies `YgiC` active-site coordinates in RCSB PDB `7UKA` (`GLU115.OE1 <-> ADP401.O2A = 2.63 Å`, `ASP102.OD2 <-> ADP401.O2A = 3.11 Å`, `ARG100.NH2 <-> ADP401.O3B = 5.82 Å`).

```bash
python3 scripts/verify_id163_7uka.py --download-pdb
```
