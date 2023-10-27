primeList = [2]
def primeChecker(number):
    if number > 1:
        for x in primeList:
            if number % x==0:
                return False
        primeList.append(number)
        return True


noOfPrime = 1
i=3

while noOfPrime != 10001:
    print(noOfPrime)
    if primeChecker(i):
        noOfPrime = noOfPrime+1
        if noOfPrime == 10001:
            break
    i += 2

print(i,"10001's prime")