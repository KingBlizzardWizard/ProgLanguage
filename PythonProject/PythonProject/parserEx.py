#Joao Victor Moreira
#Comp 350

# import treeNode
#from printTree import printTree
class treeNode:
    def __init__ (self,srcToken):
        self.value=srcToken[0]
        self.token=srcToken[1]
        self.left= None
        self.right= None

def getPrecedence(op):
    match op:
        case "Plus":
            return 1
        case "Minus":
            return 1
        case "Multiply":
            return 2
        case "Divide":
            return 2
        case "RParentheses":
            return 0
    return 0

def parse(precedence, srcList):
    if len(srcList)>1:
        leftTree = treeNode(srcList[0])
        op = treeNode(srcList[1])
        curPrecedence = getPrecedence(op.token)
        if precedence < curPrecedence:
            op.left = leftTree
            op.right = parse(curPrecedence, srcList[2:])
            return op
        else:
            return leftTree
    else:
        return treeNode(srcList[0])



# def parse(precedence, srcList):
#     if len(srcList)>1:
#         leftTree = treeNode(srcList[0])
#         op = treeNode(srcList[1])
#         curPrecedence = getPrecedence(op.token)
#         if precedence < curPrecedence:
#             op.left = leftTree
#             op.right = parse(curPrecedence, srcList[2:])
#             return op
#         else:
#             op.left = leftTree
#             if len(srcList) >2:
#                 op.right = parse(curPrecedence, srcList[2:])
#                 return op
#             else:
#                 return leftTree
#     else:
#         return treeNode(srcList[0])
