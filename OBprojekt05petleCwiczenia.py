# # liczby pierwsze
# poczatek = input("od ilu? ")
# koniec = input('do ilu? ')
# for i in range (int(poczatek), int(koniec)):
#     licznik = 0
#     for b in range (1, i):
#         if i%b==0:
#             licznik = licznik+1
#         if licznik==1:
#             print(i)

# # sprawdzanie czy liczba jest liczba pierwsza
# liczba = input("podaj liczbe: ")
# i = int(liczba)
# licznik = 0
# for b in range (1, i):
#     if i % b == 0:
#         licznik = licznik + 1
#         if licznik == 1:
#             print("liczba" ,i, "jest liczba pierwsza")
#         else:
#             print(i, " nie jest liczba pierwsza")

# # nwd odejmowaniem
# a = int(input("pierwsza liczba: "))
# b = int(input('druga liczba: '))
# while a!=b:
#     if a>b:
#         a=a-b
#     else:
#         b=b-a
# print(a)

# # nwd modulo
# a = int(input("pierwsza liczba: "))
# b = int(input('druga liczba: '))
# while b>0:
#     reszta=a%b
#     a=b
#     b=reszta
# print(a)

# # NWW
# a = int(input("pierwsza liczba: "))
# b = int(input('druga liczba: '))
# iloczyn= a*b
# nwd=1
# while b>0:
#     reszta=a%b
#     a=b
#     b=reszta
# nwd = a
# print('nww liczb: ',a,b,' wynosi: ' ,iloczyn/nwd)

# # suma cyfr liczby
# a = int(input("podaj liczbe: "))
# suma = 0
# for i in range (1, a):
#     suma=suma+i
# print('suma od 1 do ' ,a, ' wynosi ' ,suma)

# # program ktory wypisuje liczby po kolei az nie zostanie wprowadzone z klawiatury slowo gotowe potem liczy srednia wypisanych liczb i sume
# i=1
# licznik=0
# juz='nie'
#
# for i in range (1,100000000):
#     if juz != 'tak':
#         print(i)
#         licznik=licznik+1
#         juz=str(input('czy juz gotowe?'))
#         i=i+1
#     else:
#         print(licznik, licznik/(i-1))
#         break

# # program wypisujacy kolejnych 20 liczb parzystych od podanej
# a=int(input('podaj liczbe: '))
# for i in range (a, a+40):
#     if i%2==0:
#         print(i)


# n=int(input('podaj dzielnik: '))
# for i in range (0, 100):
#     if i%2==0:
#         print('liczba' ,i, ' dzieli sie przez ' ,n)

# suma = 0
# while suma<100:
#     a=int(input('podaj liczbe: '))
#     suma=suma+a
# print(suma-a)

a = int(input("Podaj poczatek przedzialu: "))
b = int(input("Podaj koniec przedzialu: "))

i = a
while i <= b:
    j = i + 1
    while j <= b:
        x = i
        y = j
        while x != y:
            if x > y:
                x = x - y
            else:
                y = y - x
        if x == 1:
            print(1,j)
        j += 1
    i += 1

