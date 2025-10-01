komento = input('Annammeko lisää kolikoita?')

while komento != 'ei':
    if komento == 'ryöstö':
        break
    print('Komento suoritetaan: ' + komento)
    komento = input('Annammeko lisää kolikoita?')

print('Tämä riittää.')


