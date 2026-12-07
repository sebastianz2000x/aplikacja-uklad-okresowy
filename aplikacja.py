import math
import tkinter as tk
from mendeleev import element

uklad_okresowy = {
    "Wodór": "H",
    "Hel": "He",
    "Lit": "Li",
    "Beryl": "Be",
    "Bor": "B",
    "Węgiel": "C",
    "Azot": "N",
    "Tlen": "O",
    "Fluor": "F",
    "Neon": "Ne",
    "Sód": "Na",
    "Magnez": "Mg",
    "Glin": "Al",
    "Krzem": "Si",
    "Fosfor": "P",
    "Siarka": "S",
    "Chlor": "Cl",
    "Argon": "Ar",
    "Potas": "K",
    "Wapń": "Ca",
    "Skand": "Sc",
    "Tytan": "Ti",
    "Wanad": "V",
    "Chrom": "Cr",
    "Mangan": "Mn",
    "Żelazo": "Fe",
    "Kobalt": "Co",
    "Nikiel": "Ni",
    "Miedź": "Cu",
    "Cynk": "Zn",
    "Gal": "Ga",
    "German": "Ge",
    "Arsen": "As",
    "Selen": "Se",
    "Brom": "Br",
    "Krypton": "Kr",
    "Rubid": "Rb",
    "Stront": "Sr",
    "Itr": "Y",
    "Cyrkon": "Zr",
    "Niob": "Nb",
    "Molibden": "Mo",
    "Technet": "Tc",
    "Ruten": "Ru",
    "Rod": "Rh",
    "Pallad": "Pd",
    "Srebro": "Ag",
    "Kadm": "Cd",
    "Ind": "In",
    "Cyna": "Sn",
    "Antymon": "Sb",
    "Tellur": "Te",
    "Jod": "I",
    "Ksenon": "Xe",
    "Cez": "Cs",
    "Bar": "Ba",
    "Lantan": "La",
    "Cer": "Ce",
    "Prazeodym": "Pr",
    "Neodym": "Nd",
    "Promet": "Pm",
    "Samar": "Sm",
    "Europ": "Eu",
    "Gadolin": "Gd",
    "Terb": "Tb",
    "Dysproz": "Dy",
    "Holm": "Ho",
    "Erb": "Er",
    "Tul": "Tm",
    "Iterb": "Yb",
    "Lutet": "Lu",
    "Hafn": "Hf",
    "Tantal": "Ta",
    "Wolfram": "W",
    "Ren": "Re",
    "Osm": "Os",
    "Iryd": "Ir",
    "Platyna": "Pt",
    "Złoto": "Au",
    "Rtęć": "Hg",
    "Tal": "Tl",
    "Ołów": "Pb",
    "Bizmut": "Bi",
    "Polon": "Po",
    "Astat": "At",
    "Radon": "Rn",
    "Frans": "Fr",
    "Rad": "Ra",
    "Aktyn": "Ac",
    "Tor": "Th",
    "Protaktyn": "Pa",
    "Uran": "U",
    "Neptun": "Np",
    "Pluton": "Pu",
    "Ameryk": "Am",
    "Kiur": "Cm",
    "Berkel": "Bk",
    "Kaliforn": "Cf",
    "Einstein": "Es",
    "Ferm": "Fm",
    "Mendelejew": "Md",
    "Nobel": "No",
    "Lorens": "Lr",
    "Rutherford": "Rf",
    "Dubn": "Db",
    "Seaborg": "Sg",
    "Bohr": "Bh",
    "Has": "Hs",
    "Meitner": "Mt",
    "Darmsztadt": "Ds",
    "Roentgen": "Rg",
    "Kopernik": "Cn",
    "Nihon": "Nh",
    "Flerow": "Fl",
    "Moskow": "Mc",
    "Liwermor": "Lv",
    "Tenes": "Ts",
    "Oganeson": "Og",
}

class Program():
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Informacje o pierwiastkach")
        self.root.geometry("405x500")
        self.root.update_idletasks()
        self.root.geometry(
            f"+{(self.root.winfo_screenwidth() - 405) // 2}"
            f"+{(self.root.winfo_screenheight() - 500) // 2}"
        )

        self.glowna_nazwa = tk.Label(self.root, text="Informacje o Pierwiastkach", wraplength=200, font=("Helvetica", 20, "bold"))
        self.glowna_nazwa.place(x=103, y=20, width=200, height=60)

        self.pole_nazwy = tk.Entry(self.root)
        self.pole_nazwy.place(x=175, y=159, width=110, height=23)

        self.wskazowka = tk.Label(self.root, text="podaj nazwę pierwiastka lub jego symbol:", wraplength=160, font=("Helvetica", 10, "bold"))
        self.wskazowka.place(x=10, y=150, width=160, height=40)

        self.info = tk.Label(self.root, text="Informacje:", font=("Helvetica", 15, "bold"))
        self.info.place(x=143, y=220, width=120, height=30)

        self.symbol = tk.Label(self.root, text="Symbol:", font=("Helvetica", 10, "bold"))
        self.symbol.place(x=20, y=260, width=90, height=26)

        self.nazwa = tk.Label(self.root, text="Nazwa:", font=("Helvetica", 10, "bold"))
        self.nazwa.place(x=20, y=286, width=90, height=26)

        self.liczba_atomowa = tk.Label(self.root, text="Liczba atomowa:", wraplength=90, font=("Helvetica", 10, "bold"))
        self.liczba_atomowa.place(x=20, y=312, width=90, height=26)

        self.elektroujemnosc = tk.Label(self.root, text="Elektroujemność(wg. Paulinga):", font=("Helvetica", 9, "bold"))
        self.elektroujemnosc.place(x=30, y=338, width=200, height=40)

        self.masa_atomowa = tk.Label(self.root, text="Masa atomowa:", font=("Helvetica", 10, "bold"))
        self.masa_atomowa.place(x=30, y=378, width=90, height=26)

        self.label10 = tk.Label(self.root, text="brak")
        self.label10.place(x=110, y=260, width=90, height=26)

        self.label11 = tk.Label(self.root, text="brak")
        self.label11.place(x=113, y=286, width=90, height=26)

        self.label12 = tk.Label(self.root, text="brak")
        self.label12.place(x=110, y=312, width=90, height=26)

        self.label13 = tk.Label(self.root, text="brak")
        self.label13.place(x=230, y=345, width=90, height=26)

        self.label14 = tk.Label(self.root, text="brak")
        self.label14.place(x=125, y=378, width=90, height=26)

        self.zatwierdz_przycisk = tk.Button(self.root, text="Zatwierdź", command=self.informacje_o_pierwiastku)
        self.zatwierdz_przycisk.place(x=300, y=154, width=96, height=32)
        self.pierwiastek = None
    def informacje_o_pierwiastku(self):
        self.pierwiastek = self.pole_nazwy.get().capitalize().strip()
        if len(self.pierwiastek) <= 2:
            for key, value in uklad_okresowy.items():
                if value == self.pierwiastek:
                    polskanazwapier = key
                    pierwsym = value
                    self.pierwiastek = element(self.pierwiastek)
        else:
            self.pierwiastek.capitalize()
            for key, value in uklad_okresowy.items():
                if key == self.pierwiastek:
                    pierwsym = value
                    self.pierwiastek = element(pierwsym)
                    polskanazwapier = key
            

        try:
            self.label10.config(text=f"{pierwsym}")
            self.label11.config(text=f"{polskanazwapier}")
            self.label12.config(text=f"{self.pierwiastek.atomic_number}")
            self.label13.config(text=f"{self.pierwiastek.en_pauling if self.pierwiastek.en_pauling is not None else 'brak'}")
            self.label14.config(text=f"{math.ceil(self.pierwiastek.atomic_weight)} u")
        except (NameError, AttributeError):
            self.label10.config(text="brak")
            self.label11.config(text="brak")
            self.label12.config(text="brak")
            self.label13.config(text="brak")
            self.label14.config(text="brak")

def main():
    program = Program()
if __name__ == '__main__':
    main()
