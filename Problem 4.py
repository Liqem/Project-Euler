for i in range(100):
    for x in range(100):
        termOne = 1000-i
        termTwo = 1000-x
        answer = termOne * termTwo
        answerString = str(answer)
        answerRev = answerString[::-1]
        if (answerString == answerRev):
            print(answer)
            break
    if (answerString == answerRev):
        break
print("end")