sukupuoli = input ('Anna biologinen sukupuoli (nainen/mies): ').lower()
arvo = int(input('Anna hemoglobiininarvo (g/l): '))

if sukupuoli == 'nainen':
    if arvo < 117:
        print('Hemoglobiinin arvo on alhainen.')
    elif arvo <= 175:
        print('Hemoglobiinin arvo on normaali.')
    else:
        print('Hemoglobiinin arvo on korkea.')
elif sukupuoli == 'mies':
    if arvo < 134:
        print('Hemoglobiinin arvo on alhainen.')
    elif arvo <= 195:
        print('Hemoglobiinin arvo on normaali.')
    else:
        print('Hemoglobiinin arvo on korkea.')
else:
    print('Virheellinen sukupuoli.')

