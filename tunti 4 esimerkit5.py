command = input('Do we give more coins?')

while command != 'no':
    if command == 'Robbery':
        break
    print('Executing command: ' + command)
    command = input('Do we give more coins?')
else:
    print('Goodbye.')

print('That is enough.')
