def consonanti(s):
    strcons = ''
    vocali = ('a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U')
    for char in s:
        if char not in vocali:
            strcons = strcons + char
            
    print(f"stringa senza vocali: {strcons}")

print("inserisci una stringa: ")
s1 = input()
consonanti(s1)