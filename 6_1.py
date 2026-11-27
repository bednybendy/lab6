from random import *
n= int(input('Введите число N '))
m=[randint(1,100) for i in range(n)]
print(f'Первоначальный список {', '.join(map(str, m))}')
print(f'Сумма {sum(m)}')
print(f'Среднее знач {sum(m)/len(m):.2f}')
print(f'Мин знач {min(m)}')
print(f'Макс знач {max(m)}')
m.sort()
print(f'Отсортированный список {', '.join(map(str,m))}')
print(f'Юез дуюликатов {', '.join(map(str,list(dict.fromkeys(m))))}')