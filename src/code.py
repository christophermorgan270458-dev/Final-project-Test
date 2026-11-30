import csv

def addGame():
    print("adding")    
    

def viewGame():
    print("viewing")


def saveGame():
    print("saving")


def main():
    filename = "data.csv"
    try:
        with open(filename, "r") as file:
            print(f"File found")
            #print(file.readlines())
    except FileNotFoundError as err:
        print(f"File not found, creating new {filename}")
        file = open(filename, "w")
    finally:
        file.close()

    running = True
    while running == True:
        userInput = input("Would you like to Add (a), View (v), or Save (s) a game?: ")
        if userInput == "a":
            addGame()
        if userInput == "v":
            viewGame()
        if userInput == "s":
            saveGame()

        userInput = input("Would you like to quit? (y/n): ")
        if userInput == "y":
            running = False









if __name__ == "__main__":
    main()