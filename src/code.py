import csv

def addGame(filename):
    print("adding")   

    print("- - - - - - - - - -")
    title = input("Title: ")
    platform = input("Platform: ")
    genre = input("Genre: ")
    hours_played = input("Hours Played: ")
    rating = input("Rating: ")
    completion_status = input("Completion Status: ")
    with open(filename, "a", newline="") as file:
        csv_writer = csv.writer(file)
        csv_writer.writerow([title, platform, genre, hours_played, rating, completion_status])

    

def viewGame(filename):
    viewall = input("View all?(y/n): ")
    if viewall == "n":
        with open(filename) as file:
            csv_reader = csv.reader(file)
            for title, platform, genre, hours_played, rating, completion_status in csv_reader:
                print(f"{title} {platform} {genre} {hours_played} {rating} {completion_status}")

    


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
            addGame(filename)
        if userInput == "v":
            viewGame(filename)
        if userInput == "s":
            saveGame(filename)

        userInput = input("Would you like to quit? (y/n): ")
        if userInput == "y":
            running = False









if __name__ == "__main__":
    main()