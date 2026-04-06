#!/usr/bin/env python3
import os

path = os.getenv("PATH")
home = os.getenv("HOME")
if len(path) != 0 and len(home) != 0:
    os.environ["PATH"] = path + home
    print(os.getenv("PATH"))