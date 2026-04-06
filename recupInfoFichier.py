#!/usr/bin/env python3

import os
import sys
from datetime import datetime

def main():
    if len(sys.argv) != 2:
        print(f"Usage : {sys.argv[0]} nom_de_fichier", file=sys.stderr)
        sys.exit(1)
    nom_fichier = sys.argv[1]

    try:
        info = os.stat(nom_fichier)

        if os.path.isdir(nom_fichier):
            print(f"Le nom {nom_fichier} correspond à un répertoire")
        elif os.path.isfile(nom_fichier):
            print(f"{nom_fichier} est un fichier ordinaire")
            print(f"La taille du fichier en octets est {info.st_size}")

            dt = datetime.fromtimestamp(info.st_mtime)
            print(f"Le jour de dernière modification est {dt.day}/{dt.month}/{dt.year}")

    except FileNotFoundError:
        print("Fichier introuvable.", file=sys.stderr)

main()
