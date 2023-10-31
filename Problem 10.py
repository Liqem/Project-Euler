primeList = [2]
def primeChecker(number):
    if number > 1:
        for x in primeList:
            if number % x==0:
                return False
        primeList.append(number)
        return True

primeSum = 2
primeNumber = 3

while primeNumber < 2000000:
    if primeChecker(primeNumber) == True:
        primeSum += primeNumber
        print(primeNumber)
    primeNumber += 2

print(primeSum)