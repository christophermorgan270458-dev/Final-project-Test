import csv

def addGame(filename):
    print("- - - - - - - - - -")
    title = input("Title: ")
    print("")
    platform = input("Platform: ")
    print("")
    genre = input("Genre: ")
    print("")
    hours_played = input("Hours Played (any whole positive number): ")
    print("")
    rating = input("Rating (any number from 0.0 - 10.0): ")
    print("")
    completion_status = input("Completion Status (Ongoing, Completed): ")
    print("")
    with open(filename, "a", newline="") as file:
        csv_writer = csv.writer(file)
        csv_writer.writerow([title, platform, genre, hours_played, rating, completion_status])



def editGame(filename, game_name, new_info, single_edit):
    games = []
    name_check = False
    row_num = None

    with open(filename, "r", newline="") as file:
        csv_reader = csv.reader(file)
        games = list(csv_reader)

    for index, row in enumerate(games):
        if row[0] == game_name:
            name_check = True
            row_num = index

    if name_check == True:
        
        # if single_edit == True:
            # filter_name = input("Which section do you want to edit? (title, platform, genre, hours_played, rating, completion_status):")

        if single_edit == False:
            games[row_num] = new_info  

        with open(filename, "w", newline="") as file:
            csv_writer = csv.writer(file)
            csv_writer.writerows(games)

    else:
        print("Oops! Game name not found.")    
    print("- - - - - - - - - -")      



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
            print("- - - - - - - - - -")
            # single_edit = input("Would you like to edit all game data or one section? (all, one): ")
            # if single_edit == "all":     
            title = input("What is the title of the game?: ")
            platform  = input("What is the platform of the game?: ")
            genre = input("What is the genre of the game?: ")
            hours_played = input("What is your hours played of the game? (any whole positive number): ")
            rating = input("What is your rating of the game? (any number from 0.0 - 10.0): ")
            completion_status = input("What is your completion status of the game? (Ongoing, Completed): ")
            new_info = [title, platform, genre, hours_played, rating, completion_status]
            editGame(filename, game_name, new_info, False)

            # elif single_edit == "one":
                # section_name = input("Which section do you want to edit? (title, platform, genre, hours played, rating, completion_status): ")
                # info = ""
                # if section_name == "title":
                    # info = input("What is the new title? : ")
                # elif section_name == "platform":
                    # info = input("What is the new platform?: ")
                # elif section_name == "genre":
                    # info = input("What is the new genre?: ")
                # elif section_name == "hours_played":
                    # info = input("What is the new hours played? (any whole positive number): ")
                # elif section_name == "rating":
                    # info = input("What is the new rating? (any number from 0.0 - 10.0): ")
                # elif section_name == "completion_status":
                    # info = input("What is the new completion status? (Ongoing, Completed): ")
                # new_info = [section_name, info]
                # editGame(filename, game_name, new_info, True)

            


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
            filtered = gameFilter(filename)
            print("- - - - - - - - - -")
            for game in filtered:
                print(f"{game[0]} {game[1]} {game[2]} {game[3]} {game[4]} {game[5]} ")
            print("- - - - - - - - - -")



        userInput = input("Would you like to quit? (q): ")
        if userInput == "q":
            running = False









if __name__ == "__main__":
    main()