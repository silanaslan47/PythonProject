import math

def yksikkohinta(halkaisija_cm, hinta):
    sade = halkaisija_cm / 2
    pinta_ala_m2 = math.pi * (sade/100) ** 2
    return hinta / pinta_ala_m2

print('Anna ensimmäisen pizzan tiedot:')
halka1 = float(input('Halkaisija (cm):'))
hinta1 = float(input('Hinta (€):'))

print('\nAnna toisen pizzan tiedot:')
halka2 = float(input('Halkaisija (cm):'))
hinta2 = float(input('Hinta (€):'))

yh1 = yksikkohinta(halka1, hinta1)
yh2 = yksikkohinta(halka2, hinta2)

print(f'\nEnsimmäisen pizzan yksikköhinta: {yh1:.2f} €/m^2')
print(f'Toisen pizzan yksikköhinta: {yh2:2f} €/m^2')

if yh1 > yh2:
    print('Ensimmäinen pizza antaa paremman vastineen rahalle.')
elif yh2 < yh1:
    print('Toinen pizz antaa paremman vastineen rahalle.')
else:
    print('Molemmilla pizzoilla sama yskikköhinta.')
