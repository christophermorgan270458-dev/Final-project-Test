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
    view_all = input("View all?(y/n): ")
    view_game = input("Would you like to a game?(y/n): ")
    with open(filename) as file:
        csv_reader = csv.DictReader(file, fieldnames=["title","platform","genre","hours_played","rating","completion_status"])
        if view_all == "y":
            for row in csv_reader:
                print(f"{row["title"]}, {row["platform"]}, {row["genre"]}, {row["hours_played"]}, {row["rating"]}, {row["completion_status"]}")
        if view_game == "y":
            game_search = input("What game would you like to view?: ")
            for row in csv_reader:
                if row["title"] == game_search:
                    print(f"{row["title"]}, {row["platform"]}, {row["genre"]}, {row["hours_played"]}, {row["rating"]}, {row["completion_status"]}")



    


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