m1=[1,2,3,4,5]
m2=[4,5,6,7,8]

s1=set(m1)
s2=set(m2)

un= s1 | s2 
int= s1&s2
deff= s1-s2

print(f'Объединение {sorted(un)}')
print(f'Пересечение {sorted(int)}')
print(f'Разность {sorted(deff)}')

un_or= m1 + [x for x in m2 if x not in m1]
int_ord= [x for x in m1 if x not in m2]