import statistics
import math

global chosenFunc

def mean(tbl):
    
    add = 0 # sum of all numbers
    totalindx = len(tbl)
    
    for value in tbl:
        add += value
    print(add / totalindx)
    return add / totalindx

def median(tbl):

    tbl = sorted(tbl)
    totalindx = len(tbl)
    possiblemedian = totalindx // 2
    median = 0

    if totalindx % 2 == 1:
        median = tbl[possiblemedian]
    else:
        median = (tbl[possiblemedian - 1] + tbl[possiblemedian]) / 2 

    print(median)
    return median

def mode(tbl): # future
    return

def range(tbl): # future
    return


funcList = {"mean": mean, "median": median}

newTbl = list(map(float, input("input your table: ").split()))
print(newTbl)
chosenFunc = input("choose your function name: ")

def check():
    global chosenFunc

    if chosenFunc not in funcList:
        print("error! function does not exist: ")
        chosenFunc = input("choose your function name: ")
        check()
    elif chosenFunc in funcList:
        funcList[chosenFunc](newTbl)

check()