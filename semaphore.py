#!/usr/bin/env python3

import threading
import random
import time
import sys
semaphore = None

def ma_fonction_thread(numThread):
    nombre_iterations = random.randint(1, 8)
    
    for _ in range(nombre_iterations):
        semaphore.acquire()
        print(f"Le thread {numThread} entre dans la section critique")
        time.sleep(random.randint(1, 9))
        
        print(f"Le thread {numThread} sort de la section critique")
        semaphore.release()
        time.sleep(random.randint(1, 9))

def main():
    global semaphore
    if len(sys.argv) != 2:
        print(f"Usage : {sys.argv[0]} nbthreadmax")
        sys.exit(0)
    try:
        max_concurrent = int(sys.argv[1])
        semaphore = threading.Semaphore(max_concurrent)
    except ValueError:
        print("nbthreadmax doit être un nombre.")
        sys.exit(1)

    threads = []
    for i in range(10):
        t = threading.Thread(target=ma_fonction_thread, args=(i,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()

main()
