import time

def misura_tempo(func):
    def wrapper(*args,**kwargs):
        inizio = time.time()
        callfunc = func(*args, **kwargs)
        fine = time.time()
        tempotot = fine-inizio
        print(f"risultato: {callfunc}")
        print(f"tempo impiegato: {tempotot}")
        return callfunc
    return wrapper 



@misura_tempo
def somma_lista(n):
    sommalista = sum(range(0,n))
    return sommalista


@misura_tempo
def cerca_primo(n):
    while True:
        n+=1
        isnumprime = all(n % i != 0 for i in range(2,n))
        if isnumprime == True: 
            return f"{n} è il primo numero primo trovato"
        
    
    

cerca_primo(3)
somma_lista(3)

    
    








        
