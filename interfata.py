import tkinter as tk
from tkinter import messagebox
from logica import ManagerBuget
from stocare import StocareJSON


class AplicatieBuget:

    def __init__(self, fereastra):
        self.fereastra = fereastra
        self.fereastra.title("P03 - Buget Personal")
        self.fereastra.geometry("760x640")

        self.stocare = StocareJSON("tranzactii.json")
        date_salvate = self.stocare.incarca()
        self.buget = ManagerBuget(date_salvate)

        self.construieste_zona_adaugare()
        self.construieste_zona_filtrare()
        self.construieste_lista()
        self.construieste_zona_statistici()

        self.actualizeaza_lista(self.buget.tranzactii)
        self.actualizeaza_statistici_generale()

    def construieste_zona_adaugare(self):
        cadru = tk.LabelFrame(self.fereastra, text="Adaugă Tranzacție", padx=10, pady=10)
        cadru.pack(fill="x", padx=10, pady=5)

        tk.Label(cadru, text="Tip:").grid(row=0, column=0, padx=5)
        self.var_tip = tk.StringVar()
        self.var_tip.set("cheltuiala")
        meniu_tip = tk.OptionMenu(cadru, self.var_tip, "venit", "cheltuiala")
        meniu_tip.grid(row=0, column=1, padx=5)

        tk.Label(cadru, text="Sumă (lei):").grid(row=0, column=2, padx=5)
        self.entry_suma = tk.Entry(cadru, width=10)
        self.entry_suma.grid(row=0, column=3, padx=5)

        tk.Label(cadru, text="Categorie:").grid(row=0, column=4, padx=5)
        self.entry_categorie = tk.Entry(cadru, width=15)
        self.entry_categorie.grid(row=0, column=5, padx=5)

        tk.Label(cadru, text="Lună:").grid(row=1, column=0, padx=5, pady=5)
        self.entry_luna = tk.Entry(cadru, width=8)
        self.entry_luna.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(cadru, text="An:").grid(row=1, column=2, padx=5, pady=5)
        self.entry_an = tk.Entry(cadru, width=10)
        self.entry_an.grid(row=1, column=3, padx=5, pady=5)

        btn_adauga = tk.Button(
            cadru,
            text="Adaugă Tranzacție",
            bg="#4CAF50",
            fg="white",
            command=self.apasa_adauga
        )
        btn_adauga.grid(row=1, column=4, columnspan=2, padx=5, pady=5, sticky="ew")

    def construieste_zona_filtrare(self):
        cadru = tk.LabelFrame(self.fereastra, text="Filtrare Cheltuieli", padx=10, pady=10)
        cadru.pack(fill="x", padx=10, pady=5)

        tk.Label(cadru, text="Categorie:").grid(row=0, column=0, padx=5)
        self.filtru_cat = tk.Entry(cadru, width=15)
        self.filtru_cat.grid(row=0, column=1, padx=5)

        tk.Label(cadru, text="Lună (opțional):").grid(row=0, column=2, padx=5)
        self.filtru_luna = tk.Entry(cadru, width=8)
        self.filtru_luna.grid(row=0, column=3, padx=5)

        tk.Label(cadru, text="An (opțional):").grid(row=0, column=4, padx=5)
        self.filtru_an = tk.Entry(cadru, width=8)
        self.filtru_an.grid(row=0, column=5, padx=5)

        btn_filtru = tk.Button(cadru, text="Filtrează", command=self.apasa_filtreaza)
        btn_filtru.grid(row=0, column=6, padx=5)

        btn_reset = tk.Button(cadru, text="Arată Tot", command=self.apasa_arata_tot)
        btn_reset.grid(row=0, column=7, padx=5)

    def construieste_lista(self):
        cadru = tk.LabelFrame(self.fereastra, text="Lista Tranzacțiilor", padx=10, pady=10)
        cadru.pack(fill="both", expand=True, padx=10, pady=5)

        self.lista_box = tk.Listbox(cadru, height=10)
        self.lista_box.pack(fill="both", expand=True)

        btn_sterge = tk.Button(
            cadru,
            text="Șterge Tranzacția Selectată",
            bg="#f44336",
            fg="white",
            command=self.apasa_sterge
        )
        btn_sterge.pack(anchor="e", pady=5)

        self.label_sold_filtrat = tk.Label(cadru, text="", fg="blue")
        self.label_sold_filtrat.pack(anchor="w", pady=2)

    def construieste_zona_statistici(self):
        cadru = tk.LabelFrame(self.fereastra, text="Statistici și Summary Categorie", padx=10, pady=10)
        cadru.pack(fill="x", padx=10, pady=5)

        self.label_sold_total = tk.Label(cadru, text="Sold total: 0.0 lei", font=("Arial", 11, "bold"))
        self.label_sold_total.grid(row=0, column=0, columnspan=3, sticky="w", pady=2)

        self.label_medie_generala = tk.Label(cadru, text="Media lunară a cheltuielilor: 0.0 lei")
        self.label_medie_generala.grid(row=1, column=0, columnspan=3, sticky="w", pady=2)

        tk.Label(cadru, text="Summary pentru categoria:").grid(row=2, column=0, sticky="w", pady=8)
        self.entry_sumar_cat = tk.Entry(cadru, width=18)
        self.entry_sumar_cat.grid(row=2, column=1, padx=5, pady=8)

        btn_sumar = tk.Button(
            cadru,
            text="Vezi Summary Categorie",
            bg="#2196F3",
            fg="white",
            command=self.apasa_summary
        )
        btn_sumar.grid(row=2, column=2, padx=5, pady=8)

        self.label_sumar_rezultat = tk.Label(
            cadru,
            text="Introdu o categorie pentru a vedea rezumatul.",
            justify="left"
        )
        self.label_sumar_rezultat.grid(row=3, column=0, columnspan=3, sticky="w", pady=5)


    def apasa_adauga(self):
        try:
            tip = self.var_tip.get()
            suma = self.entry_suma.get()
            categorie = self.entry_categorie.get()
            luna = self.entry_luna.get()
            an = self.entry_an.get()

            self.buget.adauga_tranzactie(tip, suma, categorie, luna, an)
            self.stocare.salveaza(self.buget.tranzactii)

            self.entry_suma.delete(0, tk.END)
            self.entry_categorie.delete(0, tk.END)
            self.entry_luna.delete(0, tk.END)
            self.entry_an.delete(0, tk.END)

            self.actualizeaza_lista(self.buget.tranzactii)
            self.actualizeaza_statistici_generale()
            self.label_sold_filtrat.config(text="")

        except ValueError as eroare:
            messagebox.showerror("Eroare la adăugare", str(eroare))

    def apasa_sterge(self):
        selectie = self.lista_box.curselection()
        if len(selectie) == 0:
            messagebox.showwarning("Atenție", "Selectează mai întâi o tranzacție din listă!")
            return

        index_selectat = selectie[0]
        text_rand = self.lista_box.get(index_selectat)

        parti = text_rand.split(" ")
        id_tranzactie = int(parti[1])

        try:
            self.buget.sterge_tranzactie(id_tranzactie)
            self.stocare.salveaza(self.buget.tranzactii)

            self.actualizeaza_lista(self.buget.tranzactii)
            self.actualizeaza_statistici_generale()
            self.label_sold_filtrat.config(text="")

        except ValueError as eroare:
            messagebox.showerror("Eroare la ștergere", str(eroare))

    def apasa_filtreaza(self):
        try:
            categorie = self.filtru_cat.get().strip()
            luna_text = self.filtru_luna.get().strip()
            an_text = self.filtru_an.get().strip()

            if luna_text == "":
                luna = 0
            else:
                luna = int(luna_text)

            if an_text == "":
                an = 0
            else:
                an = int(an_text)

            lista_filtrata, sold_filtrat = self.buget.filtreaza_cheltuieli(categorie, luna, an)
            self.actualizeaza_lista(lista_filtrata)

            text_filtrat = "Sold cheltuieli filtrate: " + str(sold_filtrat) + " lei (" + str(len(lista_filtrata)) + " înregistrări)"
            self.label_sold_filtrat.config(text=text_filtrat)

        except ValueError:
            messagebox.showerror("Eroare filtrare", "Luna și anul trebuie să fie numere întregi!")

    def apasa_arata_tot(self):
        self.filtru_cat.delete(0, tk.END)
        self.filtru_luna.delete(0, tk.END)
        self.filtru_an.delete(0, tk.END)
        self.label_sold_filtrat.config(text="")
        self.actualizeaza_lista(self.buget.tranzactii)

    def apasa_summary(self):
        try:
            categorie = self.entry_sumar_cat.get()
            sumar = self.buget.sumar_categorie(categorie)

            medie_rotunjita = round(sumar["medie_lunara"], 2)

            text_sumar = (
                "Summary [" + sumar["categorie"] + "]:  "
                + "Total cheltuit: " + str(sumar["total"]) + " lei  |  "
                + "Număr plăți: " + str(sumar["numar_tranzactii"]) + "  |  "
                + "Maxim: " + str(sumar["maxim"]) + " lei  |  "
                + "Minim: " + str(sumar["minim"]) + " lei  |  "
                + "Medie lunară: " + str(medie_rotunjita) + " lei"
            )
            self.label_sumar_rezultat.config(text=text_sumar, font=("Arial", 9, "bold"))

        except ValueError as eroare:
            messagebox.showerror("Eroare Summary", str(eroare))

    def actualizeaza_lista(self, lista_de_afisat):
        self.lista_box.delete(0, tk.END)
        for t in lista_de_afisat:
            rand = (
                "ID " + str(t.id)
                + " | " + t.tip.upper()
                + " | " + str(t.suma) + " lei"
                + " | Categorie: " + t.categorie
                + " | Data: " + str(t.luna) + "/" + str(t.an)
            )
            self.lista_box.insert(tk.END, rand)

    def actualizeaza_statistici_generale(self):
        sold = round(self.buget.calculeaza_sold(), 2)
        medie = round(self.buget.calculeaza_medie_lunara(), 2)

        self.label_sold_total.config(text="Sold total: " + str(sold) + " lei")
        self.label_medie_generala.config(text="Media lunară a cheltuielilor: " + str(medie) + " lei")


if __name__ == "__main__":
    radacina = tk.Tk()
    app = AplicatieBuget(radacina)
    radacina.mainloop()
