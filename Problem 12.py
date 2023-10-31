def number_of_factors(number):
    n_o_f = 0
    for i in range (1,number+1):
        if (number % i == 0):
            n_o_f += 1
    return n_o_f

def triangle_number(number):
    sum = 0
    for i in range(1,number+1):
        sum += i
    return sum

x =0 
loop = True
while loop:
    if(number_of_factors(triangle_number(x)) > 500):
        print(loop)
        loop = False
    else:
        print(x,number_of_factors(x))
        x += 1
    