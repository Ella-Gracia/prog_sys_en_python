#!/usr/bin/env python3
import sys

def main():
    try:
        saisie = input("Veuillez entrer y et x  : ").split()
        y = int(saisie[0])
        x = int(saisie[1])
    except (ValueError, IndexError):
        print("Erreur de saisie.")
        return

    while True:
        try:
            z = float(y) / x
            print(f"{y}/{x} = {z:.2f}")
            break    
        except ZeroDivisionError:
            print("Signal d'erreur de calcul flottant")
            x = int(input("Entrez x différent de zéro : "))

main()
