#!/usr/bin/env python3
import sys

print(f"Vous avez entré {len(sys.argv) - 1} mots.")
print("Leurs longueurs sont: ")
for i in range(len(sys.argv) - 1):
    print(f"{sys.argv[i+1]} = {len(sys.argv[i+1])}")
