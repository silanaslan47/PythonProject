luvut = []

while True:
    syote = input('Anna luku (tai tyhjä lopetukseen): ')
    if syote == '':
        break
    try:
        luku = int(syote)
        luvut.append(luku)
    except ValueError:
        print('Syötteen pitää olla kokonaisluku.')

luvut.sort(reverse=True)

viisi_suurinta_lukua = luvut[:5]

print('Viisi suurinta lukua:')
for I in viisi_suurinta_lukua:
    print(I)