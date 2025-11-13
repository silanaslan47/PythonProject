lentoasemat = {}

while True:
    print('\nvValitse toiminto:')
    print('1 - Lisää uusi lentoasema')
    print('2 - Hae lentoaseman tiedot')
    print('3 - Lopeta ohjelma')

    valinta = input('Anna valintasi (1/2/3):')
    if valinta == '1':
        icao = input('Anna lentoaseman ICAO-koodi:').upper()
        nimi = input('Anna lentoaseman nimi:')
        lentoasemat[icao] = nimi
        print(f'Lentoaseman {nimi} ({icao}) lisätty.')

    elif valinta == '2':
        icao = input('Anna haettavan lentoaseman icao:').upper()
        if icao in lentoasemat:
            print(f'Lentoaseman nimi: {lentoasemat[icao]}')
        else:
            print('Lentoasemaa ei löytynyt.')

    elif valinta == '3':
        print('Ohjelma lopetetaan.')

    else:
        print('Virheellinen valinta, yritä uudelleen.')

