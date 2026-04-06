#!/usr/bin/env python3
import os
BUFFER_SIZE = 256

try: 
    r, w = os.pipe()
    pid_fils = os.fork()
    if pid_fils == -1:
        print("Erreur lors de l'appel de fork()")
    if pid_fils == 0:
        print(f"Fermeture entr�e dans le fils (pid = { os.getpid()})")
        os.close(w)
        contentR = os.read(r,BUFFER_SIZE)
        print(f"Le fils {os.getpid()} a lu : {contentR}")
    else:
        print(f"Fermeture entr�e dans le père (pid = { os.getpid()})")
        os.close(r)
        contentW = f"Message du pere ({os.getpid()}) au fils"
        os.write(w, contentW.encode())
        os.wait()
except OSError:
    print("Erreur dans pipe")
