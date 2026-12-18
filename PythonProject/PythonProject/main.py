#Joao Victor Moreira
#Comp 350
import lexer
import parserEx
import evaluator
from printTree import printTree
import Decipher

if __name__ == '__main__':
#     # srcCode = "2 / 3"
#     # srcCode = "1 + 2 + 3"
#     # srcCode = "1 + 2 * 3"
#     # srcCode = "2 * 3 + 4"
#     # srcCode = "1*2*100+4"
#     # srcCode = "23 * ((1 + 5) * 33)"
#     # srcCode = "(1 + 5)+ 2)"
#     srcCode = "5-13/21+21*6"
#     print(srcCode)
#     tokSeq = lexer.tokenize(srcCode)
#     # print(tokSeq.__class__)
#     # print(tokSeq[0][0])
#     rootNode = parserEx.parse(0, tokSeq)
#     printTree(rootNode)
# #
#     eval = evaluator.evaluate(rootNode)
#     print(" = " + str(eval))


    print("\nHello baby language.\nEnter baby exp and see what you get.")
    while True:
        babyExp = input(">>> ")
        if babyExp == "poopoo":
            break

        print("ji")
        srcCode = Decipher.decipher(babyExp)
        print("ji")

        # printTree(srcCode)

        print("Interpreted as: ", srcCode)
        srcList = lexer.tokenize(srcCode)
        rootNode = parserEx.parse(0,srcList)
        result = evaluator.evaluate(rootNode)
        print("The result is: ", result)
    print("Now it is time to go poo poo.")

