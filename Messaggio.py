class Messaggio:
    def __init__(self, id, testo):
        id = self.id
        testo = self.testo

    def mostra(self):
        print(f"id: {self.id} testo: {self.testo}")




m = Messaggio(1, "ciao")
m.mostra()

