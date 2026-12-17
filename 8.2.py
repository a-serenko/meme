def deg(x, y = 2):
    if x < 0 and y % 1 != 0:
        return('Ошибка')
    else:
        return(x ** y)
print(deg(-2, 1/2))
print(deg(5))
print(deg(y = 3, x = 4))