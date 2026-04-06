#!/usr/bin/env python3
import signal
import time
import  sys

donnees = [0] * 5

def gestionnaire(numero):
    if numero == signal.SIGINT :
        print("Signal d\'interruption, sauvegarde...")
    try:
        with open("test.txt", "w") as fp:
            fp.write(" ".join(map(str, donnees)))
            print("Sauvegarde terminée, terminaison du processus")
    except IOError:
        print("Erreur lors de la sauvegarde!")
    sys.exit(0)

def main():

    signal.signal(signal.SIGINT, gestionnaire)
    for i in range(5):
        try:
            donnees[i] = int(input(f"donnees[{i}] = "))
        except ValueError:
            print("Veuillez entrer un nombre entier.")
            return
    continuer = 'o'
    while continuer.lower() == 'o':
        print("zzz...")
        time.sleep(3)
        # Affichage
        print(" ".join([f"donnees[{i}] = {val}" for i, val in enumerate(donnees)]))
        continuer = input("\nVoulez-vous continuer ? (o/n) ")

main()