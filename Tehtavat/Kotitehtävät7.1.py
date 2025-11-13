vuodenajat = ('kevät', 'kesä', 'syksy', 'talvi')

kuukausi = int(input('Anna kuukauden numero (1-12):'))
if 1 <= kuukausi <= 12:
    if kuukausi in (12, 1, 2):
        indeksi = 3
    elif kuukausi in (3, 4, 5):
        indeksi = 0
    elif kuukausi in (6, 7, 8,):
        indeksi = 1
    else:
        indeksi = 2

    print('Kuukausi kuuluu vuoden aikaan:', vuodenajat[indeksi])
else:
    print('Virheellinen kuukausi! Anna numero väliltä 1-12.')
