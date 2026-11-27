m=[[1,2,3],
   [4,5,6],
   [7,8,9],]
tr=[list(r) for r in zip(*m)]
print('Исходная матрица')
for r in m:
    for i in r:
        print(f'{i:4}',end='')
    print()
print('Транспонимарованая матрица')
for r2 in tr:
    for i in r2:
        print(f'{i:4}',end='')
    print()