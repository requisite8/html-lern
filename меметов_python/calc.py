
dictionary = {
    'banana': 'банан',
    'black' : 'черный',
    'big':'большой',
    'long':'длинный',
    'sweet':'сладкий'
}

while True:
    x = input('слово:')
    if x in dictionary:
        print(dictionary[x])
    elif x == 'quit':
        print('выход....')
        break
    else:
        print('Введите новое слово и перевод')
        y = input('Новое слово: ')
        i = input('Перевод: ')
        dictionary[y] = i
        print('Слово добавленно!')

