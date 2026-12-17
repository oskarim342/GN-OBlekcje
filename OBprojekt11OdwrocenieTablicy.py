############################################## wczyta tablice potem wyswietli wartosci od końca
n = int(input("Podaj liczbę wierszy (n): "))
m = int(input("Podaj liczbę kolumn (m): "))

# wczytanie tablicy
tablica = []
for i in range(n):
    wiersz = []
    for j in range(m):
        wartosc = int(input(f"Podaj element [{i}][{j}]: "))
        wiersz.append(wartosc)
    tablica.append(wiersz)

# wypisanie tablicy przed odwróceniem
print("\nTablica przed odwróceniem:")
for wiersz in tablica:
    print(wiersz)

# odwrócenie kolejności elementów w każdym wierszu (bez ::-1)
for i in range(n):
    wiersz = tablica[i]
    for j in range(len(wiersz)//2):
#####              jeśli wiersz=[1,2,3,4,5] to
######             j=0 zmieniamy wiersz[0] i wiersz[4] [1,2,3,4,5] -> [5,2,3,4,1]
###                j=1 zmieniamy wiersz[1] i wiersz[3] [5,2,3,4,1] -> [5,4,2,3,1]
###                j=2 już nie trzeba zamieniać
#####              len(wiersz)-1-j → element w pozycji j od końca.   len(wiersz)-1 to indeks ostatniego elementu,
######             odejmujac j mamy element symetryczny do elementu j od końca
###                for j in range(len(wiersz)//2) petla wykona sie dokladnie polowe dlugosci
###                wiersza co wystarczy do zamiany elementow

        wiersz[j], wiersz[len(wiersz)-1-j] = wiersz[len(wiersz)-1-j], wiersz[j]

# wypisanie tablicy po odwróceniu
print("\nTablica po odwróceniu kolejności elementów w wierszach:")
for wiersz in tablica:
    print(wiersz)