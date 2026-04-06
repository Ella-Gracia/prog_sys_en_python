#!/usr/bin/env python3

import os
import sys

def main():
    nomfich = "test.txt"
    try:
        with open(nomfich, "r") as fp:
            contenu = fp.read().split()
            if contenu:
                chaine = contenu[0]
                print(chaine)

    except FileNotFoundError:
        print(f"Le fichier '{nomfich}' n'existe pas.", file=sys.stderr)
    finally:
        if os.path.exists(nomfich):
            os.unlink(nomfich)

main()
