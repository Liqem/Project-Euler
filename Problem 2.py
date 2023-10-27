endTerm = 2
oneTerm = 0
twoTerm = 1
thirdTerm = 2
while endTerm < 4000000:
    oneTerm = twoTerm
    twoTerm = thirdTerm
    thirdTerm = oneTerm + twoTerm
    if thirdTerm % 2 == 0:
        endTerm = endTerm + thirdTerm
print (endTerm)