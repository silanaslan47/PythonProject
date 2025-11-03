import random

def heita_noppa(tahkot):
    return random.randint(1, tahkot)

maksimi = int(input('Anna nopan maksimisilmäluku: '))

while True:
    silmaluku = heita_noppa(maksimi)
    print(f'Heitto: {silmaluku}')
    if silmaluku == maksimi:
        break