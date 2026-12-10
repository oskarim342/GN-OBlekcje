# # napisz program wczytujacy od uzytkownika elementy 10 elementowej listy
# # nastepnie ją wyswietlajaca
# lista=[]
# for d in range(10,21):
#     liczba=int(input('podaj liczbe: '))
#     lista.append(liczba)
#
# # wyswietli liste
# print(lista)

# # program ktory wczyta od uzytkownika 10 liczbowej tablicy wartosci i wypisze ja i:
# # obliczy sume wszystkich liczb
# # obliczy sume diczb dodatnich
# # obliczy sume liczb wiekszych od k
# # obliczy suma liczb o indexach parzystych
# lista=[]
# suma=0
# suma1=0
# parzyste=0
# nparzyste=0
# k=int(input('podaj k: '))
# for d in range(1,11):
#     liczba=int(input('podaj liczbe: '))
#     lista.append(liczba)
#     suma=suma+liczba
#     if liczba%2==0:
#         parzyste=parzyste+liczba
#     if liczba > k:
#         suma1 = suma1 + liczba
#     if d%2!=0:
#         nparzyste=nparzyste+liczba
#
# print('suma wszystkich liczb wynosi: ',suma )
# print('suma wszystkich liczb parzystych wynosi: ',parzyste )
# print('suma wszystkich liczb wiekszych od' , k , 'wynosi', suma1 )
# print('suma wszystkich liczb o indexach nieparzystych wynosi', nparzyste )


# # program zapelnia tablice przypadkowymi liczbami
# lista=[]
# suma=0
# dodatnie=0
# parzyste=0
# najmniejsza=60
# import random
# for d in range(1,11):
#     liczba=random.randint(1,100)
#     lista.append(liczba)
#     suma=suma+liczba
#     if liczba%2==0:
#         parzyste=parzyste+liczba
#     if liczba > 0:
#         dodatnie=dodatnie+liczba
#     if liczba<najmniejsza:
#         najmniejsza=liczba
# print('suma= ',suma,' suma parzystych= ',parzyste,'suma dodatnich= ',dodatnie,'najmniejsza= ',najmniejsza )


# lista1=[]
# n=int(input('podaj liczbe wierszy: '))
# for i in range(n):
#     lista1.append(input('wczytaj wiersz nr '+str(i)+': ').split())  # split() dzieli lancuch znakow na wieloelementową listę
# print(lista1[1][2])         # wpisujac elementy listy wierszy musi byc conajmniej 2 i elementow po spacji min 3
# i=int(input('podaj numer wiersza ktory chcesz wypisac: '))
# print(lista1[i])
# for i in range(len(lista1)):    # wypisze elementy listy bez apostrofów i nawiasów
#     for j in range(len(lista1[i])):
#         print(lista1[i][j], end =' ')
#     print()  # sprawi ze bedzie nowa linia po wyswietleniu pierwszego wiersza
# # wypisze wierszami
# for cyfry in lista1:
#     print(cyfry)
# # wypisze pionowo
# for cyfry in lista1:
#     for dane in cyfry:
#         print(dane)
#

# lista1D=[]
# lista2D=[]
# a=int(input('ile wierszy: '))
# b=int(input('ile kolumn: '))
# for i in range(a):
#     for j in range (b):
#         lista1D.append(input('podaj liczbe: '))
#     lista2D.append(lista1D)
#     lista1D=[]
# print(lista2D)
# for i in range(a):
#     for j in range(b):
#         print(lista2D[i][j], end=' ')
#     print()


# import random
# lista1D=[]
# lista2D=[]
# a=int(input('ile wierszy: '))
# b=int(input('ile kolumn: '))
# for i in range(a):
#     for j in range (b):
#         liczba = random.randint(1, 100)
#         lista1D.append(liczba)
#     lista2D.append(lista1D)
#     lista1D=[]
# print(lista2D)
# for i in range(a):
#     for j in range(b):
#         print(lista2D[i][j], end=' ')
#     print()


import random
lista1D=[]
lista2D=[]
min=101
liczba1=101
minprzekatna=101
minwiersz=101
minimum=101
a=int(input('ile wierszy: '))
b=int(input('ile kolumn: '))
for i in range(a):
    for j in range (b):
        liczba = random.randint(1, 100)
        lista1D.append(liczba)
        if liczba<min:
            min=liczba
        if i==j and liczba<minprzekatna:
            minprzekatna=liczba
        # petla znajdujaca najmniejsze liczby w wierszu, na koniec zerowanie minwiersz
        if liczba<minwiersz:
            minimum=liczba
            minwiersz=minimum
    lista2D.append(lista1D)
    lista1D=[]
    print('c) najnizsza liczba z' ,i+1,' wiersza to: ',minimum)
    minwiersz=101
    minkolumna=101
print(lista2D)
print('a) najmniejsza liczba w tablicy jest: ', min)
print('b) najmniejsza liczba w glownej przekatnej tablicy jest: ', minprzekatna)
# wyswietlenie tablicy
for i in range(a):
    for j in range(b):
        print(lista2D[i][j], end=' ')
    print()