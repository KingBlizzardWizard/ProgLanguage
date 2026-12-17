#Joao Victor Moreira
#Comp 350

def evaluate(rootNode):
    if rootNode.left == None and rootNode.right == None:
        return int (rootNode.value)
    else:
        result = 0
        leftResult = evaluate(rootNode.left)
        rightResult = evaluate(rootNode.right)

        match rootNode.value:
            case "+":
                result = leftResult + rightResult
            case "-":
                result = leftResult - rightResult
            case "*":
                result = leftResult * rightResult
            case "/":
                result = leftResult / rightResult
        return result