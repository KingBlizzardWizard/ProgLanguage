def tokenize(srcList):
    numbList = ["1","2","3","4","5","6","7","8","9","0"]
    opperandList = ["+","-","*","/","(",")"]
    tokenList = []

    for i in range(srcList.__len__()):
        item = srcList[i]
        match item:
            case "+":
                tokenList.append(["+","Plus"])
                #print("It's a plus")
            case "-":
                tokenList.append(["-","Minus"])
                #print("It's a minus")
            case "*":
                tokenList.append(["*","Multiply"])
                #print("It's a multiply")
            case "/":
                tokenList.append(["/","Divide"])
                #print("It's a divide")
            case "(":
                tokenList.append(["(","LParentheses"])
                #print("It's a LB")
            case ")":
                tokenList.append([")","RParentheses"])
                #print("It's a RB")

        for j in range(numbList.__len__()):
            if item.__contains__(numbList[j]):
                tokenList.append([item,"Numb"])

    k=0
    l=tokenList.__len__()
    while k<l:
        if tokenList[k][1] == 'Numb':
            try:
                if tokenList[k+1][1] == 'Numb':
                    print(tokenList[k])
                    tokenList[k][0] = tokenList[k][0] + tokenList[k + 1][0]
                    del tokenList[k+1]
                    k-=1
                    l-=1
            except IndexError:
                break
        k+=1

    # print(srcList)
    # print(tokenList)
    return tokenList

