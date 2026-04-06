#!/usr/bin/env python3
import os
import sys

def main():
    try:
        os.execl("/home/anja/Documents/Prog_c/programmation/teste", "teste", "fonctionExec.c")
    except OSError:
        print("Problème : cette partie du code ne doit jamais être exécutée (execl)")

    try:
        os.execlp("emacs", "emacs", "fonctionExec.c")
    except OSError:
        print("Problème : cette partie du code ne doit jamais être exécutée (execlp)")

    path = "/home/anja/Documents/Prog_c/programmation/teste"
    arguments = ["teste", "fonctionExec.c"]
    
    try:
        os.execv(path, arguments)
    except OSError:
        print("Problème : cette partie du code ne doit jamais être exécutée (execv)")

main()
