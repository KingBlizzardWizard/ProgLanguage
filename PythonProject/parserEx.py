from unittest import case

import treeNode

srcList ="1+2+3"

def getPrecedence(op):
    match op:
        case '+':
            return 1
        case '-':
            return 3
        case '*':
            return 2
        case '/':
            return 2

def parse(precedence, srcList):
    if len(srcList)>1:
        print(treeNode.treeNode([srcList[0]]))
        leftTree = treeNode.treeNode([srcList[0]])
        op = treeNode.treeNode([srcList[1]])
        curPrecedence = getPrecedence(op.token)
        if precedence < curPrecedence:
            op.left = leftTree
            op.right = parse(precedence, srcList[2:])
            return op
        else:
            return leftTree
    else:
        return treeNode.treeNode(srcList[0])