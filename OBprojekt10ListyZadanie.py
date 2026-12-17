# program najpierw losuje tablicę dwuwymiarową o rozmiarze podanym przez uzytkownika, a potem liczy jej sumę jej elementow

import random
lista1=[]
lista2=[]
min=50
liczba1=50
minprzekatna=50
minwiersz=50
minimum=50
a=int(input('ile wierszy: '))
b=int(input('ile kolumn: '))
for i in range(a):
    for j in range (b):
        liczba = random.randint(1, 100)
        lista1.append(liczba)
        for k in range (0, len(lista1)):
            suma = lista1[k] + lista1[k + 1]
        lista2.append(lista1[j])
print(lista2)
print(suma)

