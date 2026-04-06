#!/usr/bin/env python3

import threading
import random
import time

my_mutex = threading.Lock()

def ma_fonction_thread(num_thread):
    nombre_iterations = random.randint(0, 7)
    
    for i in range(nombre_iterations):
        n = random.randint(0, 500) 
 
        with my_mutex:
            print(f"Le thread numéro {num_thread} commence son calcul")
            for _ in range(n):
                for _ in range(n):
                    pass
            
            print(f"Le thread numéro {num_thread} a fini son calcul")
     
def main():
    threads = []
    for i in range(10):
        t = threading.Thread(target=ma_fonction_thread, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

main()
