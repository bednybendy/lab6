stud=[('Иван',25,4.5),
      ('Мария',22,4.8),
      ('Пётр',30,4.2),
      ('Анна',20,4.9)]
old=max(stud,key=lambda s: s[1])
print(f'Самый старший {old[0]} {old[1]} лет')
dest=max(stud,key=lambda s: s[2])
print(f'Лучший студент {dest[0]} {dest[1]} балл')
age=sum(s[1] for s in stud)/len(stud)
print(f'Средний возраст {age}')
sort_stud=sorted(stud, key=lambda s: s[2], reverse=True)
print('\nПо баллу:')
for name, age, gpa in sort_stud:
    print(f'{name}: {gpa}')