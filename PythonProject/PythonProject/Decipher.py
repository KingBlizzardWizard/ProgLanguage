#Joao Victor Moreira
#Comp 350


dict = { "pee":"+",
         "gah": "-",
         "milk": "*",
         "heh": "/",
         "mama": "(",
         "dada": ")",
         "baaaaaaaaa": "9",
         "baaaaaaaa": "8",
         "baaaaaaa": "7",
         "baaaaaa": "6",
         "baaaaa": "5",
         "baaaa": "4",
         "baaa": "3",
         "baa": "2",
         "ba": "1",
         "b": "0"
         }

def decipher(babyExp):
    srcCode = ""
    singleWord = "".join(babyExp.split())
    test = ""
    i = 0
    l = len(singleWord)
    while i < l:
        match(singleWord[i]):
            case "a":
                test = test + "a"
                i+=1
            case "b":
                test += singleWord[i]
                while i<l-1 and (singleWord[i+1] == "a"):
                    test += singleWord[i+1]
                    i+=1
            case "d":
                test += singleWord[:i+4]
                i+=4
            case "m":
                test += singleWord[:i+4]
                i+=4
            case "h":
                test += singleWord[:i+3]
                i+=3
            case "g":
                test += singleWord[:i+3]
                i+=3
            case "p":
                test += singleWord[:i+3]
                i+=3
        # dict.get(test)
        srcCode = srcCode + dict.get(test)

        # i=len(test)
        singleWord = singleWord[len(test):]
        l = len(singleWord)
        i=0

        test =""

    return srcCode
