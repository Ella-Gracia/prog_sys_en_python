#!/usr/bin/env python3
import threading
import time
import random
import sys

def ma_fonction_thread(nbsec):
    print(f"Je suis un thread et j'attends {nbsec} secondes")
    time.sleep(nbsec)
    print("Je suis un thread et je me termine")

def main():
    random.seed()
    t1 = time.time() 
    nbsec = random.randint(0, 9) 

    my_thread = threading.Thread(target=ma_fonction_thread, args=(nbsec,))
    try:
        my_thread.start()
    except Exception as e:
        print(f"Erreur de création du thread: {e}", file=sys.stderr)
        sys.exit(1)
    my_thread.join()
    t2 = time.time()
    print(f"Dans le main, nbsec = {nbsec}")
    print(f"Duree de l'operation = {int(t2 - t1)} secondes")

main()
