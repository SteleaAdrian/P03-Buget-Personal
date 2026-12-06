class Tranzactie:

    def __init__(self, id_tranzactie, tip, suma, categorie, luna, an):
        self.id = id_tranzactie
        self.tip = tip
        self.suma = suma
        self.categorie = categorie
        self.luna = luna
        self.an = an

    def to_dict(self):
        return {
            "id": self.id,
            "tip": self.tip,
            "suma": self.suma,
            "categorie": self.categorie,
            "luna": self.luna,
            "an": self.an
        }

    @staticmethod
    def from_dict(d):
        return Tranzactie(
            d["id"],
            d["tip"],
            d["suma"],
            d["categorie"],
            d["luna"],
            d["an"]
        )


class ManagerBuget:

    def __init__(self, tranzactii_initiale=None):
        if tranzactii_initiale is None:
            self.tranzactii = []
        else:
            self.tranzactii = tranzactii_initiale

    def adauga_tranzactie(self, tip, suma, categorie, luna, an):
        tip = tip.strip().lower()
        if tip != "venit" and tip != "cheltuiala":
            raise ValueError("Tipul trebuie să fie 'venit' sau 'cheltuiala'.")

        suma = float(suma)
        if suma <= 0:
            raise ValueError("Suma trebuie să fie mai mare decât 0.")

        categorie = categorie.strip()
        if categorie == "":
            raise ValueError("Categoria nu poate fi goală.")

        luna = int(luna)
        an = int(an)
        if luna < 1 or luna > 12:
            raise ValueError("Luna trebuie să fie între 1 și 12.")

        id_maxim = 0
        for t in self.tranzactii:
            if t.id > id_maxim:
                id_maxim = t.id

        tranzactie_noua = Tranzactie(id_maxim + 1, tip, suma, categorie, luna, an)
        self.tranzactii.append(tranzactie_noua)
        return tranzactie_noua

    def calculeaza_sold(self, lista_tranzactii=None):
        if lista_tranzactii is None:
            lista_tranzactii = self.tranzactii

        total_venituri = 0.0
        total_cheltuieli = 0.0

        for t in lista_tranzactii:
            if t.tip == "venit":
                total_venituri = total_venituri + t.suma
            else:
                total_cheltuieli = total_cheltuieli + t.suma

        return total_venituri - total_cheltuieli

    def filtreaza_cheltuieli(self, categorie="", luna=0, an=0):
        rezultat = []

        for t in self.tranzactii:
            if t.tip == "cheltuiala":
                potrivire_categorie = True
                potrivire_luna = True
                potrivire_an = True

                if categorie != "" and t.categorie.lower() != categorie.lower():
                    potrivire_categorie = False

                if luna != 0 and t.luna != luna:
                    potrivire_luna = False

                if an != 0 and t.an != an:
                    potrivire_an = False

                if potrivire_categorie == True and potrivire_luna == True and potrivire_an == True:
                    rezultat.append(t)

        sold_filtrat = self.calculeaza_sold(rezultat)
        return rezultat, sold_filtrat

    def calculeaza_medie_lunara(self, categorie=""):
        luni_unice = []
        total_cheltuieli = 0.0

        for t in self.tranzactii:
            if t.tip == "cheltuiala":
                if categorie != "" and t.categorie.lower() != categorie.lower():
                    pass
                else:
                    total_cheltuieli = total_cheltuieli + t.suma
                    luna_an = str(t.luna) + "/" + str(t.an)

                    if luna_an not in luni_unice:
                        luni_unice.append(luna_an)

        if len(luni_unice) == 0:
            return 0.0

        return total_cheltuieli / len(luni_unice)

    def sterge_tranzactie(self, id_cautat):
        for t in self.tranzactii:
            if t.id == id_cautat:
                self.tranzactii.remove(t)
                return True
        raise ValueError("Nu a fost găsită nicio tranzacție cu acest ID.")

    def sumar_categorie(self, categorie):
        if categorie.strip() == "":
            raise ValueError("Trebuie să introduci o categorie pentru sumar.")



        total = 0.0
        numar_tranzactii = 0
        suma_maxima = 0.0
        suma_minima = None

        for t in self.tranzactii:
            if t.tip == "cheltuiala" and t.categorie.lower() == categorie.lower():
                total = total + t.suma
                numar_tranzactii = numar_tranzactii + 1

                if t.suma > suma_maxima:
                    suma_maxima = t.suma

                if suma_minima is None or t.suma < suma_minima:
                    suma_minima = t.suma

        if suma_minima is None:
            suma_minima = 0.0

        medie_lunara = self.calculeaza_medie_lunara(categorie)

        return {
            "categorie": categorie,
            "total": total,
            "numar_tranzactii": numar_tranzactii,
            "maxim": suma_maxima,
            "minim": suma_minima,
            "medie_lunara": medie_lunara
        }
