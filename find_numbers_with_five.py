def finder5(i):
    string_i = str(i)
    tedad = 0

    for x in range(len(string_i)):
        if string_i[x] == "5":
           tedad = tedad + 1
    
    return tedad 
tedad_kol = 0
for i in range(1, 1001):
    tedad_kol = tedad_kol + finder5(i)

print(tedad_kol)
