import random

try:
    N= int(input('Kuinka monta pistettä arvotaan?'))
    if N <= 0:
        print('Pisteiden määrän tulee olla positiivinen kokonaisluku.')
    else:
        n = 0
        for _ in range(N):
            x = random.uniform(-1, 1)
            y = random.uniform(-1, 1)
            if x**2 + y**2 < 1:
                n += 1

        pii = 4 * n / N
        print(f'Piin likiarvo arvottujen pisteiden perusteella: {pii}')
except ValueError:
    print('Anna kokonaislukuna pisteiden määrä.')
