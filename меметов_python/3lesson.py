book = {
    'title':'1984',
    'author': 'Джорж Оруэлл',
    'yaer': 1948,
    'ganre': 'Аунтиутопия'
}
player = {
    'name': 'Oleg67',
    'damage': 20.3,
    'age':5,
    'city':17,
    'isAlive': True
}

simple = {
    1: 'один',
    2: 'два'
}
player['damage'] = 22.5

player['class'] = 'некромант'
print(player)

if  'name' in player:
    print('h')

if 'hp' not in player:
    print('yyyyyyyyyyyyyy')

remove_value=player.pop('city')

last_item = player.popitem()

print('удаление последней пары:', last_item)

print(player.keys())
print(player.values())
print(player.items())

for i in  player.keys():
    print(i)

for value in player.values():
    print(value)

for key, value in player.items():
    print(f'Ключ {key},значение: {value}')


students = [
    {'name':'никитос','age':0,'grades':[5,4,3,2,1,4]},
    {'name':'ванек','age':10,'grades':[5,5,3,5,5,4]},
    {'name':'Canek','age':16,'grades':[2,2,3,2,1,2]}
]

print(students[0]['age'])
print(students[1]['name'])


for student in students:
    print(student['name'])