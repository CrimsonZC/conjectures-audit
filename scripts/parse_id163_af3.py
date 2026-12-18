#!/usr/bin/env python3
"""
parse_id163_af3.py — Reproducible 5-model AlphaFold Server parser for Conjecture #163
(YgiC/YjfC + YgiB/YjfM/GGGG + ATP + Mg2+ control suite).

Extracts for every model_0..4 in each AF3 output .zip (or extracted directory):
  - Global pTM, ipTM, ranking_score, has_clash, and enzyme-substrate chain_pair_iptm
  - C-terminal OXT -> ATP gamma-phosphate oxygens (O1G/O2G/O3G) distance
  - N-terminal N   -> ATP gamma-phosphate oxygens distance (detects N-TERM_BACKWARD poses)
  - Catalytic Arg (YgiC ARG100 / YjfC ARG101) -> ATPg and -> C-term OXT distances
  - C-terminal 4-residue motif pLDDT and internal GGFG -> ATPg distance (if present; local construct numbering)

Usage:
  python3 scripts/parse_id163_af3.py fold_task_a.zip fold_task_b.zip fold_task_c.zip
"""

import argparse
import glob
import json
import math
import os
import tempfile
import zipfile
from collections import defaultdict

AA3_TO_1 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C",
    "GLN": "Q", "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I",
    "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P",
    "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V",
}


def _parse_seq_id(rec: dict) -> int:
    for key in ("_atom_site.auth_seq_id", "_atom_site.label_seq_id"):
        val = rec.get(key)
        if val is not None and val not in (".", "?"):
            try:
                return int(val)
            except ValueError:
                pass
    return 0


def parse_cif_atoms(cif_path: str):
    headers = []
    in_atom = False
    chains = defaultdict(list)
    res_plddt = defaultdict(dict)
    res_seq = defaultdict(dict)

    with open(cif_path, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if line.startswith("_atom_site."):
                headers.append(line.strip())
                in_atom = True
            elif in_atom and (line.startswith("ATOM ") or line.startswith("HETATM ")):
                parts = line.split()
                if len(parts) < len(headers):
                    continue
                rec = dict(zip(headers, parts))
                model_num = rec.get("_atom_site.pdbx_PDB_model_num")
                if model_num not in (None, ".", "?", "1"):
                    continue
                alt = rec.get("_atom_site.label_alt_id", ".")
                if alt not in (".", "?", "A"):
                    continue
                grp = rec.get("_atom_site.group_PDB")
                ch = rec.get("_atom_site.auth_asym_id") or rec.get("_atom_site.label_asym_id")
                comp = rec.get("_atom_site.label_comp_id")
                seq_id = _parse_seq_id(rec)
                atom = rec.get("_atom_site.label_atom_id")
                xyz = (
                    float(rec["_atom_site.Cartn_x"]),
                    float(rec["_atom_site.Cartn_y"]),
                    float(rec["_atom_site.Cartn_z"]),
                )
                bfac = float(rec.get("_atom_site.B_iso_or_equiv", "0.0"))
                chains[ch].append((grp, comp, seq_id, atom, xyz, bfac))
                if grp == "ATOM" and atom == "CA" and seq_id > 0:
                    res_plddt[ch][seq_id] = bfac
                    res_seq[ch][seq_id] = AA3_TO_1.get(comp, "X")
            elif in_atom and line.startswith("#"):
                in_atom = False

    seqs = {}
    for ch, d in res_seq.items():
        seqs[ch] = "".join(d[k] for k in sorted(d))
    return chains, seqs, res_plddt


def min_dist(atoms_a, atoms_b):
    if not atoms_a or not atoms_b:
        return (float("inf"), "", "")
    best = (float("inf"), "", "")
    for a in atoms_a:
        for b in atoms_b:
            d = math.dist(a[4], b[4])
            if d < best[0]:
                best = (d, f"{a[1]}{a[2]}.{a[3]}", f"{b[1]}{b[2]}.{b[3]}")
    return best


def fmt_dist(val: float) -> str:
    return f"{val:.2f}A" if math.isfinite(val) else "N/A"


def analyze_dir(run_dir: str, label: str):
    cifs = sorted(glob.glob(os.path.join(run_dir, "**", "*_model_*.cif"), recursive=True))
    if not cifs:
        print(f"[WARN] No *_model_*.cif found in {label}")
        return

    print("=" * 96)
    print(f"RUN: {label}")
    for cif_path in cifs:
        base = os.path.basename(cif_path)
        idx = base.split("_model_")[-1].split(".")[0]
        summ_candidates = glob.glob(os.path.join(os.path.dirname(cif_path), f"*summary_confidences_{idx}.json"))
        summ = {}
        if summ_candidates:
            with open(summ_candidates[0], "r", encoding="utf-8") as sf:
                summ = json.load(sf)

        chains, seqs, res_plddt = parse_cif_atoms(cif_path)
        # Preserve _atom_site chain order to stay aligned with AF3 chain_pair_iptm indices
        all_chains = list(chains.keys())
        prot_chains = [c for c in all_chains if c in seqs and len(seqs[c]) > 0]
        if len(prot_chains) < 2:
            print(f"  [SKIP] model_{idx}: requires >=2 protein chains (enzyme + substrate), found {len(prot_chains)}")
            continue
        prot_chains.sort(key=lambda c: len(seqs[c]), reverse=True)
        enz_ch, sub_ch = prot_chains[0], prot_chains[1]
        atp_ch = next((c for c in all_chains if any(a[1] == "ATP" for a in chains[c])), None)

        enz_idx = all_chains.index(enz_ch)
        sub_idx = all_chains.index(sub_ch)
        pair_mat = summ.get("chain_pair_iptm")
        if (
            isinstance(pair_mat, list)
            and enz_idx < len(pair_mat)
            and isinstance(pair_mat[enz_idx], list)
            and sub_idx < len(pair_mat[enz_idx])
        ):
            pair_iptm = pair_mat[enz_idx][sub_idx]
        else:
            pair_iptm = None

        enz_seq = seqs[enz_ch]
        sub_seq = seqs[sub_ch]
        cat_arg_pos = 100 if enz_seq.startswith("MERVSITE") else (101 if enz_seq.startswith("MLRHNVPV") else 100)

        atp_g = [a for a in chains[atp_ch] if a[1] == "ATP" and a[3] in ("O1G", "O2G", "O3G")] if atp_ch else []
        sub_res_ids = sorted(res_plddt[sub_ch].keys())
        sub_len = len(sub_seq)
        sub_first_res = sub_res_ids[0]
        sub_last_res = sub_res_ids[-1]
        oxt_atoms = [a for a in chains[sub_ch] if a[2] == sub_last_res and a[3] == "OXT"]
        n1_atoms = [a for a in chains[sub_ch] if a[2] == sub_first_res and a[3] == "N"]
        arg_atoms = [a for a in chains[enz_ch] if a[2] == cat_arg_pos and a[3] in ("NH1", "NH2", "NE")]

        d_oxt_atp = min_dist(oxt_atoms, atp_g)
        d_n1_atp = min_dist(n1_atoms, atp_g)
        d_oxt_arg = min_dist(oxt_atoms, arg_atoms)
        d_arg_atp = min_dist(arg_atoms, atp_g)

        # Safe comparison even when OXT or N1 is missing (distance = +inf)
        oxt_d, n1_d = d_oxt_atp[0], d_n1_atp[0]
        if oxt_d <= 5.0 and oxt_d < n1_d:
            pose = "C-TERM_IN_POCKET"
        elif n1_d <= 5.0 and n1_d < oxt_d:
            pose = "N-TERM_BACKWARD"
        else:
            pose = "NO_POCKET_INSERTION"

        tail_seq = sub_seq[-4:]
        tail_ids = sub_res_ids[-4:]
        tail_plddt = [round(res_plddt[sub_ch].get(i, 0.0), 2) for i in tail_ids]

        ggfg_str = ""
        ggfg_pos = sub_seq.find("GGFG")
        if ggfg_pos != -1 and atp_g:
            ggfg_ids = set(sub_res_ids[ggfg_pos:ggfg_pos + 4])
            ggfg_atoms = [a for a in chains[sub_ch] if a[2] in ggfg_ids]
            d_ggfg = min_dist(ggfg_atoms, atp_g)
            ggfg_str = f" | GGFG({min(ggfg_ids)}-{max(ggfg_ids)})->ATPg={fmt_dist(d_ggfg[0])}"

        oxt_pair = f" ({d_oxt_atp[1]}<->{d_oxt_atp[2]})" if math.isfinite(oxt_d) else ""
        print(
            f"  model_{idx}: pTM={summ.get('ptm')} ipTM={summ.get('iptm')} "
            f"rank={summ.get('ranking_score')} pair_ipTM(Enz,Sub)={pair_iptm} "
            f"clash={summ.get('has_clash')} | Pose={pose}"
        )
        print(
            f"    Enz={enz_ch}({len(enz_seq)}aa) Sub={sub_ch}({sub_len}aa, ...{tail_seq}) "
            f"| Cterm pLDDT={tail_plddt}"
        )
        print(
            f"    OXT->ATPg={fmt_dist(oxt_d)}{oxt_pair} "
            f"| N1->ATPg={fmt_dist(n1_d)} "
            f"| OXT->ARG{cat_arg_pos}={fmt_dist(d_oxt_arg[0])} "
            f"| ARG{cat_arg_pos}->ATPg={fmt_dist(d_arg_atp[0])}{ggfg_str}"
        )


def main():
    ap = argparse.ArgumentParser(description="Parse AlphaFold Server .zip or extracted folders for ID-163.")
    ap.add_argument("inputs", nargs="+", help="Paths to AF3 .zip files or extracted job directories")
    args = ap.parse_args()

    for inp in args.inputs:
        if os.path.isdir(inp):
            analyze_dir(inp, inp)
        elif zipfile.is_zipfile(inp):
            with tempfile.TemporaryDirectory() as tmp:
                with zipfile.ZipFile(inp) as zf:
                    zf.extractall(tmp)
                analyze_dir(tmp, os.path.basename(inp))
        else:
            print(f"[ERROR] Unsupported path: {inp}")


if __name__ == "__main__":
    main()
