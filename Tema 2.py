from itertools import count

elevi=["Ana", "Bogdan", "Carmen", "Darius", "Elena"]
note=[9,         7,        10,       4,       8]
elev_nou        = "Felix"
nota_elev_nou   = 6
elev_de_sters   = "Darius"

interogari_nume = ["Ana", "Mara", "Elena", "stop"]

absente = [1, 0, 2, 3, 0]

for i in range(len(elevi)):
    print(elevi[i], end=" are nota ")
    print(note[i])
    nota_max=max(note)
    nota_min = min(note)



print("---------------")

print(nota_max)
print(nota_min)
suma=sum(note)
cate=len(note)
media=(suma/cate)
print(media)

print("---------------")
minim=5
for i in range(len(note)):
