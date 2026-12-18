#!/usr/bin/env python3
"""
verify_id163_7uka.py — Verify experimental active-site anchors of E. coli YgiC
in ADP-bound crystal structure PDB 7UKA (chain A: ARG100, ASP102, GLU115 vs. ADP401).

Usage:
  python3 scripts/verify_id163_7uka.py --download-pdb
  python3 scripts/verify_id163_7uka.py --pdb-7uka 7UKA.cif.gz
"""

import argparse
import gzip
import math
import os
import tempfile
import urllib.request

DEFAULT_CACHE_DIR = os.path.join(tempfile.gettempdir(), "conjectures_audit_pdb_cache")


def download_7uka(cache_dir: str) -> str:
    os.makedirs(cache_dir, exist_ok=True)
    out = os.path.join(cache_dir, "7UKA.cif.gz")
    if not os.path.exists(out):
        url = "https://files.rcsb.org/download/7UKA.cif.gz"
        req = urllib.request.Request(url, headers={"User-Agent": "conjectures-audit/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp, open(out, "wb") as f:
            f.write(resp.read())
    return out


def open_text(path: str):
    return gzip.open(path, "rt", encoding="utf-8", errors="replace") if path.endswith(".gz") else open(path, "r", encoding="utf-8", errors="replace")


def main():
    ap = argparse.ArgumentParser(description="Verify YgiC active-site residues in PDB 7UKA.")
    ap.add_argument("--pdb-7uka", help="Path to 7UKA.cif(.gz)")
    ap.add_argument("--download-pdb", action="store_true", help="Auto-download 7UKA.cif.gz from RCSB PDB")
    ap.add_argument("--cache-dir", default=DEFAULT_CACHE_DIR, help="Cache directory (default: system temp dir)")
    args = ap.parse_args()

    path = args.pdb_7uka or (download_7uka(args.cache_dir) if args.download_pdb else None)
    if not path:
        ap.error("Provide --pdb-7uka or --download-pdb.")

    headers, atoms, adp = [], [], []
    in_atom = False
    with open_text(path) as fh:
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
                if rec.get("_atom_site.type_symbol") == "H":
                    continue
                ch = rec.get("_atom_site.auth_asym_id")
                if ch != "A":
                    continue
                grp = rec.get("_atom_site.group_PDB")
                comp = rec.get("_atom_site.label_comp_id")
                seq = rec.get("_atom_site.auth_seq_id")
                atom = rec.get("_atom_site.label_atom_id")
                xyz = (float(rec["_atom_site.Cartn_x"]), float(rec["_atom_site.Cartn_y"]), float(rec["_atom_site.Cartn_z"]))
                if grp == "ATOM" and seq in ("100", "102", "115"):
                    atoms.append((comp, seq, atom, xyz))
                elif grp == "HETATM" and comp == "ADP" and seq == "401":
                    adp.append((comp, seq, atom, xyz))
            elif in_atom and line.startswith("#"):
                in_atom = False

    if not adp:
        raise ValueError(f"ADP401 not found in chain A of {path}")

    print("=== PDB 7UKA (Chain A) Active-Site Anchors vs. ADP401 ===")
    for pos in ("100", "102", "115"):
        res_atoms = [a for a in atoms if a[1] == pos]
        if not res_atoms:
            raise ValueError(f"Residue {pos} not found in chain A of {path}")
        best = min(
            ((math.dist(a[3], l[3]), f"{a[0]}{a[1]}.{a[2]}", f"{l[0]}{l[1]}.{l[2]}") for a in res_atoms for l in adp),
            key=lambda x: x[0],
        )
        print(f"  {best[1]:12s} <-> {best[2]:12s} = {best[0]:.2f} A")


if __name__ == "__main__":
    main()
