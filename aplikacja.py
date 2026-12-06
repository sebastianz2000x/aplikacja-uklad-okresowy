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

pierw = input("Podaj nazwę pierwiastka lub jego symbol: ").capitalize().strip()


if len(pierw) <= 2:
    for key, value in uklad_okresowy.items():
        if value == pierw:
            polskanazwapier = key
            pierwsym = value
    pierw = element(pierw)
else:
    pierw.capitalize()
    for key, value in uklad_okresowy.items():
        if key == pierw:
            pierwsym = value
            pierw = element(pierwsym)
            polskanazwapier = key
            

try:
    print(f"Symbol: {pierwsym}")
    print(f"Nazwa: {polskanazwapier}")
    print(f"Liczba Atomowa: {pierw.atomic_number}")
    print(f"Elektroujemność(wg. skali Paulinga): {pierw.en_pauling}")
    print(f"Masa Atomowa: {pierw.atomic_weight}")
except (NameError, AttributeError):
    print("Nieprawidłowa nazwa pierwiastka, nie znaleziono")

