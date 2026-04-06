#!/usr/bin/env python3
import sys

def saisisEntier():

    try:
        n = int(input("Veuillez entrer un entier : "))
        return n
    except ValueError:
        print("Entrer un nombre entier")
        return 0

def afficheDecimal(n):
    print(f"L'entier n vaut {n}")

def afficheHexa(n):
    print(f"L'entier n vaut {n:x}")

def execAffiche(fonc_aff, n):
    fonc_aff(n)

def main():
    foncSais = saisisEntier
    entier = foncSais()
    print("Voulez-vous afficher l'entier n en décimal (d) ou en hexa (x) ?")
    rep = input().strip().lower()
    if rep == 'd':
        execAffiche(afficheDecimal, entier)
    elif rep == 'x':
        execAffiche(afficheHexa, entier)
main()
