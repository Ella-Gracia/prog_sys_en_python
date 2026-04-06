#!/usr/bin/env python3

import os
import sys

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} repertoire1 [repertoire2 ...]", file=sys.stderr)
        sys.exit(1)
    for i in range(1, len(sys.argv)):
        repertoire = sys.argv[i]
        try:
            contenu = os.listdir(repertoire)
            print(f"Répertoire {repertoire}")
            for entree in contenu:
                print(entree, end=" ")
        except FileNotFoundError:
            print(f"Erreur : Le répertoire '{repertoire}' est incorrect.", file=sys.stderr)
        except PermissionError:
            print(f"Erreur : Droits insuffisants pour le répertoire '{repertoire}'.", file=sys.stderr)
        except NotADirectoryError:
            print(f"Erreur : '{repertoire}' n'est pas un répertoire.", file=sys.stderr)

main()
