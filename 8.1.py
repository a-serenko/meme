def calc(x, y, z):
    if z == '+' or z == '-' or z == '*' or z == '/':
        match z:
            case '+':
                return(x + y)
            case '-':
                return(x - y)
            case '*':
                return(x * y)
            case '/':
                if y == 0:
                    print('Нельзя делить на ноль')
                    return None
                else:
                    return(x / y)
    else:
        print('Ошибка, операция неизвестна')
        return None
print(calc(4, 9, '+'))
print(calc(7, 6, '-'))
print(calc(2, 3, '*'))
print(calc(8, 5, '/'))
print(calc(6, 7, '%'))
print(calc(1, 0, '/'))