#Joao Victor Moreira
#Comp 350
import lexer
import parserEx
import evaluator
from printTree import printTree

if __name__ == '__main__':
    # srcCode = "2 / 3"
    # srcCode = "1 + 2 + 3"
    # srcCode = "1 + 2 * 3"
    # srcCode = "2 * 3 + 4"
    srcCode = "1 + 2 * 3 + 4"
    print(srcCode)
    tokSeq = lexer.tokenize(srcCode)
    # print(tokSeq.__class__)
    # print(tokSeq[0][0])
    rootNode = parserEx.parse(0, tokSeq)
    printTree(rootNode)

    eval = evaluator.evaluate(rootNode)
print(eval)


