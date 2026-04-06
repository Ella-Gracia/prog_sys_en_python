#!/usr/bin/env python3

def afficheMessage(message):
    print(message)

def main():
    a = input("Saisissez un entier :")
    x = input("Saisissez un reel : ")
    s = f"vous avez tapé : a = {a} x = {x}"
    afficheMessage(s)

main()
