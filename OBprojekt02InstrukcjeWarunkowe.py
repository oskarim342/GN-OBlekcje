"""
napis = "ministerstwo do spraw niezbyt istotnych"
napis1 = "MINISTERSTWO DO SPRAW NIEZBYT ISTOTNYCH"

print(type(napis))
print(napis.upper())                            # WIELKIE LITERY
print(napis1.lower())                           # MALE LITERY
print(napis.title())                            # WIELKIE PIERWSZE LITERY SLOW I POMNIEJSZA POZOSTALE
print(napis1.title())
print(napis1.replace("I", "X"))     # ZAMIENIA I NA X
x = len(napis1)                                 # DLUGOSC STRINGU
print(x)                                        # WYPISUJE DLUGOSC STRINGU
print(napis1.count("IS"))                       # LICZY ILE RAZY W STRINGU WYSTEPUJA ZNAKI PODANE W NAWIASIE
print(napis.strip())                            # POZBAWI NA POCZATKU I NA KONCU SPACJI
print(napis1.strip("MINI"))                     # POZBAWIA PODANEGO W NAWIASIE CIAGU ZNAKOW
print(napis.split())                            # ROZDZIELA CIAG ZNAKOW PO SPACJI W CUDZYSLOWIACH
"""

"""
napis = "ministerstwo;do;spraw;niezbyt;istotnycch"
print(napis.split(";"))                         # ROZDZIELA CIAG ZNAKOW TAM GDZIE WPISANY JEST SREDNIK

napis = "ministerstwo do spraw niezbyt istotnych"
napis = napis.upper()
print(napis)
print(napis.strip("MINI").title().replace('i', 'x'))
"""
"""
lancuch = "123456789"
print(lancuch[2])                               # WYTNIE Z POCZATKU 2 ZNAK
# PYTHON LICZY OD ZERA
print(lancuch[-2])                              # WYTNIE OD KONCA DRUGI ZNAK
print(lancuch[2:5])                             # WYTNIE OD 2 ZNAKU DO 6 ZNAKU ALE BEZ 5TEGO ZNAKU
print(lancuch[:5])                              # WYTNIE PIEC PIERWSZYCH ZNAKOW
print(lancuch[:-3])                             # WYTMOE Z COAGI BEZ 3 OSTATNICH ZNAKOW
print(lancuch[0:6:2])                           # WYTNIE OD PIERWSZEJ DO SIODMEJ CO DRUGI ZNAK
print(len(lancuch))                             # DLUGOSC LANCUCHA
print(lancuch[0:len(lancuch):2])                # WYTNIE OD POCZATKU DO KONCA LANCUCHA CO DRUGI ZNAK
print(lancuch[::2])                             # TO SAMO CO WYZEJ
"""

x = 4
if (x > 7):
    print('liczba ' + str(x) + ' jest wieksza od 7')
# LACZENIE str I WSTAWIENIE ZMIENNYCH
else:
    print('liczba ' + str(x) + ' jest mniejsza 7')
y = 166
if (y > 180):
# MOZNA STOSOWAC or I and W WARUNKU W JEDNYM NAWIASIE ZAPISAC
    print('liczba ' + str(y) + ' jest wieksza od 160')
elif (y > 170):
    print('liczba ' + str(y) + 'jest mniejsza od 170')
elif (y > 160):
    print('liczba ' + str(y) + ' jest mniejsza od 160')
else:
    print('liczba ' + str(y) + ' jest mniejsza od 160')

print('koniec programu')
# while - DOPOKI NIE NASTAPI COS YO WYKONAJ:
x = 1
while (x <= 10):
    print(x)
    x = x +  1