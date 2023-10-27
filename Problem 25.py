termOne = 0
termTwo = 1
termThree = 2
index = 3

while len(str(termThree)) < 1000:
    termOne = termTwo
    termTwo = termThree
    termThree = termTwo+termOne
    print(termThree,"\n")
    index += 1

print("\n",termThree,"final term")
print("index",index)