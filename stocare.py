import json
import os
from logica import Tranzactie


class StocareJSON:

    def __init__(self, nume_fisier="tranzactii.json"):
        self.nume_fisier = nume_fisier

    def incarca(self):
        if os.path.exists(self.nume_fisier) == False:
            return []

        fisier = open(self.nume_fisier, "r", encoding="utf-8")
        lista_dictionare = json.load(fisier)
        fisier.close()

        tranzactii = []
        for d in lista_dictionare:
            t = Tranzactie.from_dict(d)
            tranzactii.append(t)

        return tranzactii

    def salveaza(self, tranzactii):
        lista_dictionare = []
        for t in tranzactii:
            lista_dictionare.append(t.to_dict())

        fisier = open(self.nume_fisier, "w", encoding="utf-8")
        json.dump(lista_dictionare, fisier, indent=4)
        fisier.close()
