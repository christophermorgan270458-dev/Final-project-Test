import csv

def addGame(filename):
    print("adding")   

    print("- - - - - - - - - -")
    title = input("Title: ")
    print("")
    platform = input("Platform: ")
    print("")
    genre = input("Genre: ")
    print("")
    hours_played = input("Hours Played: ")
    print("")
    rating = input("Rating: ")
    print("")
    completion_status = input("Completion Status: ")
    print("")
    with open(filename, "a", newline="") as file:
        csv_writer = csv.writer(file)
        csv_writer.writerow([title, platform, genre, hours_played, rating, completion_status])



def editGame(filename, game_name, new_row):
    games = []
    name_check = False
    row_num = None

    with open(filename, "r", newline="") as file:
        csv_reader = csv.DictReader(file)
        games = list(csv_reader)

    for index, row in enumerate(games):
        if row[0] == game_name:
            name_check = True
            row_num = index

    if name_check == True:
        games[row_num] = new_row  
        with open(filename, "w", newline="") as file:
            csv_writer = csv.writer(file)
            csv_writer.writerows(games)

    else:
        print("Oops! Game name not found.")          



def deleteGame(filename, game_name):
    games = []
    name_check = False
    row_num = None

    with open(filename, "r", newline="") as file:
        csv_reader = csv.DictReader(file)
        games = list(csv_reader)

    for index, row in enumerate(games):
        if row[0] == game_name:
            name_check = True
            row_num = index  

    if name_check == True:
        games.pop(row_num)
        with open(filename, "w", newline="") as file:
            csv_writer = csv.writer(file)
            csv_writer.writerows(games)    

    else:
        print("Oops! Game name not found.")       


# def gameSearch():


def gameFilter(filename):
    #filter should only be title,platform,genre,hours_played,rating,completion_status
    #filter returns a list of games the filter worked on

    games = []
    filter_list = []
    filter = input("How do you want to filter the Games? (title, platform, genre, hours_played, rating, completion_status): ")
    filter_name = input("What is the filter?: ")
    location = 0
    with open(filename) as file:
        csv_reader = csv.reader(file)
        games = list(csv_reader)
    
    for index, row in enumerate(games[0]):
        if row == filter:
            location = index

    games.pop(0)
    
    for index, row in enumerate(games):
        if row[location] == filter_name:
            filter_list.append(games[index])

    return filter_list


def gameStats(filename, stat_type):
    # returns total hours played or average rating based off of input
    if stat_type == "total hours":
        with open(filename) as file:
            csv_reader = csv.DictReader(file)
            hours = 0
            for row in csv_reader:
                hours += int(row["hours_played"])
            return hours

    elif stat_type == "average rating":
        with open(filename) as file:
            csv_reader = csv.DictReader(file)
            tally = 0
            rating = 0
            for row in csv_reader:
                rating += float(row["rating"])
                tally += 1
            return rating//tally


def viewGame(filename, view_all, view_game):
    with open(filename) as file:
        csv_reader = csv.DictReader(file)
        print("- - - - - - - - - -")
        if view_all == "y":
            for row in csv_reader:
                print(f"{row["title"]}, {row["platform"]}, {row["genre"]}, {row["hours_played"]}, {row["rating"]}, {row["completion_status"]}")
        if view_game == "y":
            game_search = input("What game would you like to view?: ")
            for row in csv_reader:
                if row["title"] == game_search:
                    print(f"{row["title"]}, {row["platform"]}, {row["genre"]}, {row["hours_played"]}, {row["rating"]}, {row["completion_status"]}")
        print("- - - - - - - - - -")        



def main():
    filename = "data.csv"
    try:
        with open(filename, "r") as file:
            print(f"File found")
            #print(file.readlines())
    except FileNotFoundError as err:
        print(f"File not found, creating new {filename}")
        with open(filename, "w", newline="") as file:
            csv_writer = csv.writer(file)
            csv_writer.writerow(["title","platform","genre","hours_played","rating","completion_status"])

    running = True
    while running == True:
        print("")
        print("")
        userInput = input("Would you like to View Game Statistics (s), Add (a), View (v), Edit (e), Filter (f), or Delete (d) a game?: ")
        print("")
        print("")

        if userInput == "a":
            addGame(filename)


        elif userInput == "v":
            view_all = input("View all?(y/n): ")
            view_game = input("View specific game?(y/n): ")
            viewGame(filename, view_all, view_game)


        elif userInput == "e":
            game_name = input("What is the name of the game you want to edit?: ")

            title = input("What is the title of the game?: ")
            platform  = input("What is the platform of the game?: ")
            genre = input("What is the genre of the game?: ")
            hours_played = input("What is your hours played of the game?: ")
            rating = input("What is your rating of the game?: ")
            completion_status = input("What is your completion status of the game?: ")
            new_row = [title, platform, genre, hours_played, rating, completion_status]

            editGame(filename, game_name, new_row)


        elif userInput == "d":
            game_name = input("What is the name of the game you want to DELETE?: ")
            deleteGame(filename, game_name)


        elif userInput == "s":
            game_stats = input("Would you like to view the total hours, or the average rating? (t, a): ")
            if game_stats == "t":
                print(gameStats(filename, "total hours"))
            if game_stats == "a":
                print(gameStats(filename, "average rating"))


        elif userInput == "f":
            print(gameFilter(filename))


        userInput = input("Would you like to quit? (y/n): ")
        if userInput == "y":
            running = False









if __name__ == "__main__":
    main()