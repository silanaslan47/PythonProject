muunnoskerroin = 2.54

while True:
    tuumat = float(input('Anna pituus tuumina (negatiivinen lopettaa): '))

    if tuumat < 0:
        print('Ohjelma loptetaa.')
        break

    senttimetrit = tuumat * muunnoskerroin
    print(f'{tuumat} tuumaa on {senttimetrit:.2f} senttimetriä.')
