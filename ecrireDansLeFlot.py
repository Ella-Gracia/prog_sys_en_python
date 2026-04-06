#!/usr/bin/env python3
import sys
import os

def main():
    nom_fichier = "test.txt"
    try:
        os.mkfifo(nom_fichier, 644)
    except OSError:
        print("Problème de création du noeud de tube")
        sys.exit(1)
    try:
        with open(nom_fichier, "w") as fp:
            fp.write("coucou")
    finally:
        if os.path.exists(nom_fichier):
            os.unlink(nom_fichier)
main()