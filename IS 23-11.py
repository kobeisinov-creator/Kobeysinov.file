a = [3,8,15,22,7,14,9,30,11,18]
max_odd = None
for x in a:
    if x % 2 !=0:
        if max_odd is None or x > max_odd:
            max_odd = x
if max_odd is not None:
    print("макс нечетное число:",max_odd)
else:
    print("нечетных чисел нет")

A = [
    [5, 2, 7, 1],
    [9, 3, 4, 6],
    [8, 12, 11, 10],
    [15, 14, 13, 16]
]

n = 4
max_diag = A[0][n-1]
for i in range(n):
    if A[i][n-1-i] > max_diag:
        max_diag = A[i][n-1-i]

print("Максимум по дополнительной диагонали:", max_diag)
