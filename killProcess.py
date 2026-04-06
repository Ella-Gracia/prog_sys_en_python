#!/usr/bin/env python3

import os
import sys
import signal

def main():
    if len(sys.argv) != 2:
        print(f"Usage {sys.argv[0]} pid", file=sys.stderr)
        sys.exit(1)

    try:
        pidToSend = int(sys.argv[1])
    except ValueError:
        print("Erreur : Le PID doit être un nombre entier.")
        sys.exit(1)

    reponse = input(f"Etes-vous sûr de vouloir tuer le processus {pidToSend}? (o/n) ")
    if reponse.lower() == 'o':
        try:
            os.kill(pidToSend, signal.SIGTERM)
            print(f"Signal SIGTERM envoyé au processus {pidToSend}.")
        except ProcessLookupError:
            print(f"Erreur : Le processus {pidToSend} n'existe pas.")
        except PermissionError:
            print(f"Vous n'avez pas les permissions pour tuer ce processus.")
        except Exception:
            print(f"Une erreur est survenue")

main()
