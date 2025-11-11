def factoriel(n):
    result = 1
    while n > 0:
        result *= n
        n-=1
    return result

def pascal(n, p):
    coeff = factoriel(n)/(factoriel(p)*(factoriel(n-p)))
    return coeff

def binome(a, b, exp):
    if exp < 0:
        print('pas d\'exposant négatif')
        return
    if type(a) == int and type(b) == int:
        result = (a + b)**exp
        print(result)
        return
    elif type(a) == str and type(b) == str:
        if exp == 0:
            print(1)
        elif exp == 1:
            print(a + ' + ' + b)
        else:
            result = [str(a), '^', str(exp)]
            for i in range(1, exp):
                result.append(' ')
                result.append('+')
                result.append(' ')
                result.append(str(pascal(exp, i)))
                result.append(str(a))
                if i != exp-1:
                    result.append('^')
                    result.append(str(exp-i))
                result.append(str(b))
                if i != 1:
                    result.append('^')
                    result.append(str(i))
            result.append(' ')
            result.append('+')
            result.append(' ')
            result.append(str(b))
            result.append('^')
            result.append(str(exp))
            final_result = ''
            for ele in result:
                final_result += ele
            print(final_result)
        return
    else:
        if type(a) == int:
            result = [str(a**exp)]
            for i in range(1, exp):
                result.append(' ')
                result.append('+')
                result.append(' ')
                coeff = pascal(exp, i)*(a**(exp-i))
                result.append(str(coeff))
                result.append(str(b))
                if i != 1:
                    result.append('^')
                    result.append(str(i))
            result.append(' ')
            result.append('+')
            result.append(' ')
            result.append(str(b))
            result.append('^')
            result.append(str(exp))
            final_result = ''
            for ele in result:
                final_result += ele
            print(final_result)
        else:
            result = [str(a), '^', str(exp)]
            for i in range(1, exp):
                result.append(' ')
                result.append('+')
                result.append(' ')
                coeff = pascal(exp, i)*(b**(i))
                result.append(str(coeff))
                result.append(str(a))
                if i != exp-1:
                    result.append('^')
                    result.append(str(exp-i))
            result.append(' ')
            result.append('+')
            result.append(' ')
            result.append(str(b**exp))
            final_result = ''
            for ele in result:
                final_result += ele
            print(final_result)


binome(3, -1, 10)
binome(3, 4, -8)
binome('a', 'b', 6)
binome(2, 'b', 4)
binome('a', 3, 2)