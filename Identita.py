a = [1,2,3]
b = [1,2,3]

if a == b:
    print("a e b sono uguali apparentemente")
    
print(f"a is b produce false perche puntano ad indirizzi diversi in memoria: {a is b}") 


#dimostrazione:
print(f"questo è l'indirizzo di a:{id(a)}")
print(f"questo è l'indirizzo di b:{id(b)}")
