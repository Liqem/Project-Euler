def sumSquare():
    total = 0
    for i in range (1,101):
        total = total + i**2
    return total

def squareSum():
    total = 0
    for i in range (1,101):
        total = total + i
        
    total = total**2
    return total

print(squareSum()-sumSquare())
