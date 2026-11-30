import csv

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



    with open(filename, "r") as file:
        print("works")


if __name__ == "__main__":
    main()