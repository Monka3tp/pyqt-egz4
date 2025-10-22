from operator import index

tekst = input("Wprowadź tekst do zaszyfrowania: ")
klucz = int(input("Podaj klucz: "))

def szyfr_cezara(tekst, klucz):
    tablica_liter = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    tekst_zaszyfrowany = ""

    for litera in tekst:
        if litera in tablica_liter:
            index = tablica_liter.index(litera)
            nowy_index = (index + klucz) % len(tablica_liter)
            tekst_zaszyfrowany += tablica_liter[nowy_index]
        else:
            tekst_zaszyfrowany += litera

    return tekst_zaszyfrowany

print(szyfr_cezara(tekst, klucz))




