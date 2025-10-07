list = []
total = 0

for i in range(7):
    x = int(input('Введите число: '))
    list.append(x)
    total += x
    
print('сумма: ',total)

print(total/7)

for g in range(len(list)):

    