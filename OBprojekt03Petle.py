for x in range (1, 12):
    print(x)

for y in range (1, 12, 2):
    print(y)

for z in range (12, 1, -2):
    print(z)

for a in range (1, 11):
    for b in range(1, 11):
        print(a * b)

# INSTRUKCJA BREAK
for p in range (1, 100, 1):
    print(p)
    if(p % 37 == 0):    # GDY ZNAJDZIE PODZIELNA PRZEZ 37 PRZRYWA
        break

# DZIELENIE PRZEZ 0
for r in range (-11, 10):
    if(r == 0):
        continue
    print(1/r)