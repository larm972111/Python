def maiuscolo(func):   # maiuscolo è il decoratore, riceve la funzione da decorare come parametro
    def wrapper(*args, **kwargs):   # wrapper è la funzione che si mette in mezzo, accetta qualsiasi parametro perché non sa cosa riceverà la funzione originale
        risultato = func(*args, **kwargs)   # chiama la funzione originale (saluta) con i suoi parametri e salva il risultato
        return risultato.upper()    # restituisce il risultato maiuscolo
    return wrapper # il decoratore maiuscolo restituisce wrapper al posto della funzione originale

@maiuscolo
def saluta():
    return "ciao"

messaggio = saluta()
print(messaggio)

# DUBBI:
# 1. @maiuscolo fa: saluta = maiuscolo(saluta) → quindi maiuscolo è una chiamata che deve restituire qualcosa
# 2. return wrapper è dentro maiuscolo ma fuori da wrapper → perché è maiuscolo che deve restituire wrapper, non wrapper stessa
# 3. come verificarlo → breakpoint su return wrapper: scrivi wrapper nella console, segna l'indirizzo
#    poi breakpoint su saluta(): scrivi saluta → stesso indirizzo = saluta è diventata wrapper
# 4. perche servono entrambi i return?
#return wrapper (riga 5) → serve a log per restituire la funzione sostituta — senza questo saluta diventerebbe None
#return risultato (riga 4) → serve a wrapper per restituire il risultato della funzione originale — senza questo se saluta restituisse qualcosa, andresti perso
#Sono su due livelli diversi: uno restituisce una funzione, l'altro restituisce il risultato di una funzione.
# 5. perché return risultato sta per ultimo in wrapper?
#    return termina la funzione — prima esegui tutto il codice che vuoi (print prima, func, print dopo), poi restituisci
# 6. perché print dentro wrapper non ha bisogno di return?
#    print esegue un'azione visibile senza restituire nulla — return serve solo quando la funzione produce un valore da usare fuori
# 7. senza return risultato il decoratore funziona lo stesso?
#    sì, ma solo se la funzione originale non restituisce nulla — se restituisce un valore, senza return risultato andrebbe perso
#    esempio: se saluta() facesse return "ciao", messaggio = saluta() sarebbe None senza return risultato