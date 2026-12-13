#Joao Victor Moreira
#Comp 350
import lexer
import parserEx

def printTree(treeRoot):
    if treeRoot.token == "Numb":
        print(treeRoot.value, end="")
    else:
        print("(",end="")
        printTree(treeRoot.left)
        print(treeRoot.value, end="")
        printTree(treeRoot.right)
        print(")", end="")

if __name__ == '__main__':
    srcCode = "1  + 2*3"
    tokSeq = lexer.tokenize(srcCode)
    rootNode = parserEx.parse(0, tokSeq)
    printTree(rootNode)



