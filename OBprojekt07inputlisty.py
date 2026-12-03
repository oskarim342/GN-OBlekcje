name=input("podaj imie ")
print("witaj {name}" .format(name=name))
lista=[]
lista=input("podaj pesel: ")
print(lista[:])
print(lista[1])
print("----------------------------------------------------------------")
lista=[1,2,3,4,5,8,13,21,43,55,1,1,1,"batman"]
print(len(lista))
print(lista.count(1))
podlista=lista[2:6]
print(podlista)
kopia=lista.copy()
print(kopia)
fib=[1,3,5,8,13,21,34,55]
print(sum(fib), max(fib), min(fib))
print(fib.index(13))    # zwraca na ktorym miejscu wystepuje liczba 13

# program liczacy srednia, mediane i mode itp
import statistics
seq=[5,6,8,6,5,6.5,6,6,9,9,9,9,6,1,0]
print(statistics.mean(seq))
print(statistics.median(seq))
print(statistics.mode(seq))