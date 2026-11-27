try:
    n=int(input('Введите количество элементов списка'))
    m=[]
    for i in range(n):
        print(f'Элемент {i+1}')
        a=int(input('Введите элемент '))
        m.append(a)
    b=sorted(m)
    if n<0:
        print('невозможное количество элементов списка')
    elif b==m: print('Список отсортирован')
    else: print('список не отсортирован')
except ValueError:
    print('это не число')