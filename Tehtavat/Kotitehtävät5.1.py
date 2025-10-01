import random

luku = int(input('Kuinka monta arpakuutiota heitetään?'))

summa = 0

for i in range(luku):
    heitto = random.randint(1, 6)
    summa += heitto

print('Silmälukujen summa on:', summa)
