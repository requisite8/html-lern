lenght1 = 5
width1 = 3
area1 = lenght1 * width1
print(f'площадь комнаты 1{area1}')


lenght2 = 5
width2 = 3
area2 = lenght2 * width2
print(f'площадь комнаты 2{area2}')


#функция
def great():
    '''эта функция пишет привет'''
    print('Привет, это моя первая фукция')

# ВЫзов функции

great()
great()
great()


# name = аргумент функции, который может быть использован в функции

def great(name):
    '''эта функция пишет привет'''
    print(f'Привет {name}, это моя первая фукция')
great('oleg')
great('dd')


# функция с несколькими параметрами
def introuse(name,age,city):
    '''рассказ о человеке'''
    print(f'меня зовут {name},мне {age} лет, я живу в городе: {city}')

introuse('Oleg',42 ,'17')


def cak(lenght, width):
    area = lenght * width
    return area
room_area = cak(5,3)
print(f'Плщадь комнаты:{room_area}')

##########################################
#def isAdult(age):
 #   if age >= 18:
 #       return True
#    else:
#        return False

#if isAdult('Доступ разрешен'):
#    print('Доступ разрешен')
#else:
#    print('катись от сюда малой')

def circle_area(radius):
    return  3.14 * (radius**2)
g = circle_area(int(input('круг: ')))
print(f'площадь круга{g}')

def max_of_threer(a,b,c):
    total = 0
    number = [a,b,c]
    for i in number:
        if i > total:
            total = i
    return total

f = max_of_threer(int(input('три цифры: ')),int(input('три цифры: ')),int(input('три цифры: ')))
print('максимальное число', f)

