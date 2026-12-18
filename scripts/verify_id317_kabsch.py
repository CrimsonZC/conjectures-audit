#!/usr/bin/env python3
"""
verify_id317_kabsch.py — Reproducible 5-residue active-site Kabsch superposition
for Conjecture #317 (A0ABV7GLV8 bacterial HET vs. 7NAK SARM1 TIR & 7UXU AbTir).

Checks performed:
  1. Loads model-1 CA and CB coordinates from mmCIF (.cif or .cif.gz) files.
  2. Computes internal S/D/W/E CA distance matrices.
  3. Performs proper Kabsch superposition (enforcing det(R) = +1, no mirror reflection)
     for both 5-atom (CA-only) and 10-atom (CA+CB) sets.
  4. Reports per-residue CA/CB deviations and CA->CB vector tilt angles.
  5. Verifies all 6 S/D/W/E edges per pair (18 edges across 3 pairs with --het)
     against the Euclidean triangle inequality.

Usage:
  python3 scripts/verify_id317_kabsch.py --het fold_2026_12_18_18_27_model_0.cif --download-pdb
  python3 scripts/verify_id317_kabsch.py --pdb-7nak 7NAK.cif.gz --pdb-7uxu 7UXU.cif.gz  # control-only mode
"""

import argparse
import gzip
import math
import os
import sys
import tempfile
import urllib.request
import numpy as np

RESIDUE_MAPS = {
    "A0ABV7GLV8": ("A", [("S", "SER", 44), ("Y", "TYR", 45), ("D", "ASP", 115), ("W", "TRP", 182), ("E", "GLU", 186)]),
    "7NAK":       ("A", [("S", "SER", 567), ("Y", "TYR", 568), ("D", "ASP", 594), ("W", "TRP", 638), ("E", "GLU", 642)]),
    "7UXU":       ("A", [("S", "SER", 140), ("H", "HIS", 141), ("D", "ASP", 167), ("W", "TRP", 204), ("E", "GLU", 208)]),
}

DEFAULT_CACHE_DIR = os.path.join(tempfile.gettempdir(), "conjectures_audit_pdb_cache")


def open_text(path: str):
    if path.endswith(".gz"):
        return gzip.open(path, "rt", encoding="utf-8", errors="replace")
    return open(path, "r", encoding="utf-8", errors="replace")


def download_rcsb(pdb_id: str, out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"{pdb_id}.cif.gz")
    if not os.path.exists(out_path):
        url = f"https://files.rcsb.org/download/{pdb_id}.cif.gz"
        req = urllib.request.Request(url, headers={"User-Agent": "conjectures-audit/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp, open(out_path, "wb") as f:
            f.write(resp.read())
    return out_path


def load_ca_cb(cif_path: str, chain_id: str, targets: list):
    wanted = {seq_id: (label, resn) for label, resn, seq_id in targets}
    found = {}
    headers = []
    in_atom = False

    with open_text(cif_path) as fh:
        for line in fh:
            if line.startswith("_atom_site."):
                headers.append(line.strip())
                in_atom = True
            elif in_atom and (line.startswith("ATOM ") or line.startswith("HETATM ")):
                parts = line.split()
                if len(parts) < len(headers):
                    continue
                rec = dict(zip(headers, parts))
                if rec.get("_atom_site.group_PDB") != "ATOM":
                    continue
                model_num = rec.get("_atom_site.pdbx_PDB_model_num")
                if model_num not in (None, ".", "?", "1"):
                    continue
                ch = rec.get("_atom_site.auth_asym_id") or rec.get("_atom_site.label_asym_id")
                if ch != chain_id:
                    continue
                alt = rec.get("_atom_site.label_alt_id", ".")
                if alt not in (".", "?", "A"):
                    continue
                seq_str = rec.get("_atom_site.auth_seq_id") or rec.get("_atom_site.label_seq_id")
                try:
                    seq_id = int(seq_str)
                except (TypeError, ValueError):
                    continue
                if seq_id not in wanted:
                    continue
                atom_name = rec.get("_atom_site.label_atom_id")
                if atom_name not in ("CA", "CB"):
                    continue
                comp = rec.get("_atom_site.label_comp_id")
                xyz = np.array([
                    float(rec["_atom_site.Cartn_x"]),
                    float(rec["_atom_site.Cartn_y"]),
                    float(rec["_atom_site.Cartn_z"]),
                ], dtype=float)
                key = (seq_id, atom_name)
                if key not in found:
                    found[key] = (comp, xyz)
            elif in_atom and line.startswith("#"):
                in_atom = False

    ca_list, cb_list, names = [], [], []
    for label, expected_resn, seq_id in targets:
        if (seq_id, "CA") not in found or (seq_id, "CB") not in found:
            raise ValueError(f"Missing CA/CB for {expected_resn}{seq_id} in {cif_path} chain {chain_id}")
        comp_ca, ca = found[(seq_id, "CA")]
        comp_cb, cb = found[(seq_id, "CB")]
        if comp_ca != expected_resn:
            raise ValueError(f"Residue mismatch at {seq_id}: expected {expected_resn}, got {comp_ca}")
        ca_list.append(ca)
        cb_list.append(cb)
        names.append(f"{comp_ca}{seq_id}")
    return np.array(ca_list), np.array(cb_list), names


def kabsch(mobile: np.ndarray, ref: np.ndarray):
    m_mean = mobile.mean(axis=0)
    r_mean = ref.mean(axis=0)
    P = mobile - m_mean
    Q = ref - r_mean
    H = P.T @ Q
    U, _, Vt = np.linalg.svd(H)
    raw_det = float(np.linalg.det(Vt.T @ U.T))
    d = 1.0 if raw_det >= 0.0 else -1.0
    R = Vt.T @ np.diag([1.0, 1.0, d]) @ U.T
    proper_det = float(np.linalg.det(R))
    aligned = P @ R.T + r_mean
    diff = aligned - ref
    rmsd = float(np.sqrt(np.sum(diff ** 2) / len(mobile)))
    return rmsd, raw_det, proper_det, R, m_mean, r_mean, np.linalg.norm(diff, axis=1)


def vec_angle_deg(v1: np.ndarray, v2: np.ndarray) -> float:
    cos_t = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
    cos_t = float(np.clip(cos_t, -1.0, 1.0))
    return math.degrees(math.acos(cos_t))


def sdwe_distances(ca: np.ndarray):
    # Indices [0, 2, 3, 4] correspond to S, D, W, E
    idx = [0, 2, 3, 4]
    sub = ca[idx]
    return np.linalg.norm(sub[:, None, :] - sub[None, :, :], axis=-1)


def report_pair(mob_name, mob_data, ref_name, ref_data):
    m_ca, m_cb, m_res = mob_data
    r_ca, r_cb, r_res = ref_data

    print(f"\n--- {mob_name} (mobile) -> {ref_name} (reference) ---")
    rmsd_ca, raw_d, prop_d, R_ca, m_mu, r_mu, devs_ca = kabsch(m_ca, r_ca)
    print(f"[CA-only, 5 atoms] RMSD = {rmsd_ca:.3f} A | det(raw) = {raw_d:+.6f} | det(R_proper) = {prop_d:+.6f}")
    for i in range(5):
        v_m = (m_cb[i] - m_ca[i]) @ R_ca.T
        v_r = r_cb[i] - r_ca[i]
        ang = vec_angle_deg(v_m, v_r)
        print(f"  {m_res[i]:6s} <-> {r_res[i]:6s}: CA = {devs_ca[i]:.3f} A | CA->CB angle = {ang:6.2f} deg")

    m_10 = np.vstack([m_ca, m_cb])
    r_10 = np.vstack([r_ca, r_cb])
    rmsd_10, raw_d10, prop_d10, R_10, _, _, devs_10 = kabsch(m_10, r_10)
    print(f"[CA+CB, 10 atoms]  RMSD = {rmsd_10:.3f} A | det(raw) = {raw_d10:+.6f} | det(R_proper) = {prop_d10:+.6f}")
    for i in range(5):
        v_m = (m_cb[i] - m_ca[i]) @ R_10.T
        v_r = r_cb[i] - r_ca[i]
        ang = vec_angle_deg(v_m, v_r)
        print(f"  {m_res[i]:6s} <-> {r_res[i]:6s}: CA = {devs_10[i]:.3f} A | CB = {devs_10[i+5]:.3f} A | angle = {ang:6.2f} deg")

    # Euclidean triangle inequality self-check on S/D/W/E edges
    dm = sdwe_distances(m_ca)
    dr = sdwe_distances(r_ca)
    sdwe_idx = [0, 2, 3, 4]
    labels = ["S", "D", "W", "E"]
    all_pass = True
    print("[Triangle inequality check on S/D/W/E CA distances]")
    for a in range(4):
        for b in range(a + 1, 4):
            lhs = abs(dm[a, b] - dr[a, b])
            rhs = devs_ca[sdwe_idx[a]] + devs_ca[sdwe_idx[b]]
            ok = lhs <= rhs + 1e-6
            all_pass = all_pass and ok
            print(f"  {labels[a]}-{labels[b]}: |{dm[a,b]:.2f} - {dr[a,b]:.2f}| = {lhs:.3f} A <= {rhs:.3f} A -> {'PASS' if ok else 'FAIL'}")
    print(f"  OVERALL TRIANGLE INEQUALITY: {'PASS' if all_pass else 'FAIL'}")
    if not all_pass or abs(prop_d - 1.0) > 1e-5 or abs(prop_d10 - 1.0) > 1e-5:
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description="Verify ID-317 5-residue active-site Kabsch superposition.")
    ap.add_argument("--het", help="Path to A0ABV7GLV8 AF3 model_0.cif")
    ap.add_argument("--pdb-7nak", help="Path to 7NAK.cif(.gz)")
    ap.add_argument("--pdb-7uxu", help="Path to 7UXU.cif(.gz)")
    ap.add_argument("--download-pdb", action="store_true", help="Auto-download 7NAK and 7UXU from RCSB PDB")
    ap.add_argument("--cache-dir", default=DEFAULT_CACHE_DIR, help="Directory for downloaded PDB files (default: system temp dir)")
    args = ap.parse_args()

    p7nak = args.pdb_7nak or (download_rcsb("7NAK", args.cache_dir) if args.download_pdb else None)
    p7uxu = args.pdb_7uxu or (download_rcsb("7UXU", args.cache_dir) if args.download_pdb else None)
    if not p7nak or not p7uxu:
        ap.error("Provide --pdb-7nak and --pdb-7uxu, or pass --download-pdb.")

    loaded = {}
    for key, path in [("A0ABV7GLV8", args.het), ("7NAK", p7nak), ("7UXU", p7uxu)]:
        if path:
            ch, targets = RESIDUE_MAPS[key]
            loaded[key] = load_ca_cb(path, ch, targets)

    print("=== 1. INTERNAL CA DISTANCE MATRICES (S, D, W, E) ===")
    for key, (ca, cb, names) in loaded.items():
        d = sdwe_distances(ca)
        print(f"\n[{key}] {[names[i] for i in [0, 2, 3, 4]]}")
        for r_i, lbl in enumerate(["S", "D", "W", "E"]):
            print(f"  {lbl}: " + "  ".join(f"{d[r_i, c_i]:6.2f}" for c_i in range(4)))

    print("\n=== 2. PROPER KABSCH SUPERPOSITIONS ===")
    report_pair("7UXU", loaded["7UXU"], "7NAK", loaded["7NAK"])
    if "A0ABV7GLV8" in loaded:
        report_pair("A0ABV7GLV8", loaded["A0ABV7GLV8"], "7NAK", loaded["7NAK"])
        report_pair("A0ABV7GLV8", loaded["A0ABV7GLV8"], "7UXU", loaded["7UXU"])


if __name__ == "__main__":
    main()
