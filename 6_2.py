n=int(input('Введите число элеметнов '))
m=[];d=[]
for i in range(n):
    a=int(input('Введите элемент '))
    m.append(a)
for i in range(len(m)):
    if m.count(m[i])>1:
        if m[i] not in d:
            d.append(m[i])
if len(d)>0: print(f'Дубликаты {', '.join(map(str, d))}')
else: print('Дубликатов нет')