def summa_lista(luku_lista):
    summa = 0
    for luku in luku_lista:
        summa += luku
    return summa

numerot = [3, 7, 1, 9, 4]
tulos = summa_lista(numerot)
print(f'Listan {numerot} summa on {tulos}.')
