#!/usr/bin/env python3
import os
import sys
import struct
import math

def main():
    try:
        r,w = os.pipe()
    except OSError:
        print("Erreur dans la pipe")
        sys.exit(1)
    pid_fils = os.fork()
    if pid_fils == -1:
        print("Erreur dans fork")
    if pid_fils == 0:
        os.close(w)
        donnes_recup = os.read(r,8)
        contentR = struct.unpack('d', donnes_recup)[0]
        print(f"Le fils {os.getpid()} a lu : {contentR}")
        os.close(r)
    else:
        print(f"Fermeture sortie dans le père {os.getpid()}")
        os.close(r)
        try:
            x = float(input("Entrer la valeur de x: "))
            contentW = math.sin(x)
            donnee_envoie = struct.pack('d', contentW)
            os.write(w, donnee_envoie)
        except:
            print("Entrer un nombre")
        os.close(w)
        os.wait()
main()
