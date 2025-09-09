pituus = int(input('Anna kuhan pituus senttimetreinä:'))

if pituus < 37:
    puuttuu = 37 - pituus
    print(f'kuha on alamittainen. Laske se takaisin järveen! Pituutta puuttuu {puuttuu} cm ')
else:
    print('Kuha on mittakelpoinen')
