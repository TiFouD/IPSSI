#!/usr/bin/env python3
import argparse
from itertools import islice
from pathlib import Path

def echantillonner(src: Path, dst: Path, n_lignes: int = 300, encodage: str = "utf-8"):
    dst.mkdir(parents=True, exist_ok=True)

    for csv_path in sorted(src.glob("*.csv")):
        out_path = dst / csv_path.name
        with open(csv_path, "r", encoding=encodage, newline="") as f_in, \
             open(out_path, "w", encoding=encodage, newline="") as f_out:
            f_out.writelines(islice(f_in, n_lignes))
        print(f"{csv_path.name} -> {out_path}")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Échantillonne les N premières lignes de chaque CSV.")
    p.add_argument("dossier", type=Path, help="Dossier contenant les CSV")
    p.add_argument("-o", "--sortie", type=Path, default=None,
                   help="Dossier de sortie (défaut : <dossier>_echantillon)")
    p.add_argument("-n", "--lignes", type=int, default=300,
                   help="Nombre de lignes à copier (défaut : 300)")
    p.add_argument("-e", "--encodage", default="utf-8",
                   help="Encodage des fichiers (défaut : utf-8)")
    args = p.parse_args()

    sortie = args.sortie or args.dossier.with_name(args.dossier.name + "_echantillon")
    echantillonner(args.dossier, sortie, args.lignes, args.encodage)