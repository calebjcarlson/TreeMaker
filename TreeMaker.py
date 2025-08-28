import random

def GetSize():
    size = input("How big would you like your tree (0-50)? ")
    size = size.strip()
    size = int(size)

    if size < 0 or size > 50:
        print("Sorry, that's not within range.")
        exit
    else:
        return(size)
    

def PrintTop(size, choice):

    i = size
    space = ""

    while i != 0:
        space = (space + " ")
        i-=1
    
    TopPrint = (space + choice[0])
    print()
    print(TopPrint)

def PrintBody(size, choice):
    choice = choice

    left = ''
    right = ''
    space = ''
    ToPrint = size
    SpaceSize = size

    while SpaceSize != 0:
        space = (space + ' ')
        SpaceSize-=1

    while ToPrint != 0:
        left = (left + choice[2])
        right = (right + choice[3])
        space = space[1:] 
        ToPrint-=1
        print(space + left + choice[1] + right)

def GenChoice():

    UserChoice = input("Would you like random (r) or default (d)? ")


    TopOptions = ['^', '*', '|', '.', '+', '!']
    BodyOptions = ['|', '!', '8', '*', '^', 'I', 'M', 'v', 'T', 'Y', '+']
    LeftBranchOptions = ['*', '/', '[', '-', '_', '<']
    RightBranchOptions = ['*', '\\', ']', '-', '_', '>']

    if UserChoice in ['d', 'D', 'default', 'Default']:
        TopRandom = 2
        BodyRandom = 0
        BranchRandom = 1
    else:
        TopRandom = random.randint(0, 5)
        BodyRandom = random.randint(0, 10)
        BranchRandom = random.randint(0, 5)

    choice = [TopOptions[TopRandom], BodyOptions[BodyRandom], LeftBranchOptions[BranchRandom], RightBranchOptions[BranchRandom]]

    return(choice)

def PrintBase(size):
    i = size
    space = ""

    while i != 0:
        space = (space + " ")
        i-=1
    
    if size > 30:
        thickness = "|||||||||||"
        space = space[5:]
    elif size > 8:
        thickness = "|||||"
        space = space[2:]
    else:
        thickness = '|'

    BasePrint = (space + thickness)
    print(BasePrint)

    if size > 25:
        print(BasePrint)
        print(BasePrint)
    elif size > 12:
        print(BasePrint)
    else:
        pass

    

def main():
    choice = GenChoice()
    size = GetSize()
    PrintTop(size, choice)
    if size == 0:
        pass
    else:
        PrintBody(size, choice)
    PrintBase(size)

if __name__ == "__main__":
    main()
