lista=[]
lista3=[1,2,3,"baba jaga patrzy"]
print(lista3)   #listy moga zawierac elementy roznych rodzajow

lista4=[1,2,3,lista3]   # pobieranie elementow z listy
print(lista4)

print(lista3[2])
print(lista3[-1])    # pobieranie element 1 i 2 bo 3 nie bo zbior z prawej niedomkniety
print(lista3[1:3])  # pobierze element od 2 do przedostatniego
print(lista3[1:-1])   #python liczy od zera

print(lista3[1:len(lista3)-1]) # to samo

lista5=[1,2,3,4,5,6,7,"a","b","c"]
print(lista5[:3])
print(lista5[2:])   # bez pierwszego i drugiego elementu

print(lista5[:])