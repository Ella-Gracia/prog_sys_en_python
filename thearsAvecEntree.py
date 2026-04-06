#!/usr/bin/env python3

import threading
import sys

def ma_fonction_thread(resultContainer):
    try:
        resultat = int(input("Je suis un thread. Veuillez entrer un entier: "))
        resultContainer['v'] = resultat
    except ValueError:
        print("Erreur : Ce n'est pas un entier.")
        resultContainer['v'] = 0

def main():
    resultContainer = {'v': None}
    my_thread = threading.Thread(target=ma_fonction_thread, args=(resultContainer,))
    
    try:
        my_thread.start()
    except Exception:
        print(f"Erreur de création du thread")
        sys.exit(1)
    my_thread.join()
    ret = resultContainer['v']
    print(f"Dans le main, ret = {ret}")

main()
