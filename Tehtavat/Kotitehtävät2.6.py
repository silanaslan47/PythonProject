#Tehtävä 6

import random

#kolmenumeroinen koodi (0-9)
koodi1 = ''
for _ in range(3): koodi1 = str(random.randint(0, 9))

#nelinumeroinen koodi (1-6)
koodi2 = ''
for _ in range(4): koodi2 = str(random.randint(1, 6))


print(f'kolmenumeroinen koodi (0, 9): {koodi1}')
print(f'nelinumeroinen koodi (1-6): {koodi2}')
