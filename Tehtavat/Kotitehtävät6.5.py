def poista_parittomat(luku_lista):
    parilliset = []
    for luku in luku_lista:
        if luku % 2 == 0:
            parilliset.append(luku)
    return parilliset

numerot = [3, 6, 7, 8, 1, 10, 13, 14]
karsittu_lista = poista_parittomat(numerot)

print(f'Alkuperäinen lista:{numerot}')
print(f'Karsittu lista (vain parilliset): {karsittu_lista}')
