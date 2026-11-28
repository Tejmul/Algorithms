
x = int(input())
while True:
    print(x, end=" ")
    if x == 1:
        break
    if x % 2 == 1:
        x = 3 * x + 1
    else:
        x = x // 2
