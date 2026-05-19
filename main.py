import os

from db import Db, Table
from functions import MenuFunctions

class Display():
    @staticmethod
    def clear():
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def pressEnterToContinue():
        input("Press Enter to continue...")

def createDb(db):
    db.CreateTable("Recordings", Table(["ID", "Name", "Category", "Priority", "Completed", "Day Streak"]))

def temp_insertIntoDb(db):
    allRecordings = {
        1: (1, "Drink water", "Habit", "Medium", False, 3),
        2: (2, "Do morning exercise", "Habit", "High", True, 7),
        3: (3, "Read 20 pages", "Habit", "Medium", False, 1),
        4: (4, "Learn 10 words", "Study", "High", True, 5),
        5: (5, "Reply to emails", "Work", "Medium", False, 0),
        6: (6, "Do Python homework", "Study", "High", True, 2),
        7: (7, "Clean the room", "Home", "High", False, 0),
        8: (8, "Walk for 30 minutes", "Health", "Medium", True, 4),
        9: (9, "Meditate", "Health", "Low", False, 6),
        10: (10, "Plan the day", "Productivity", "High", True, 8),
        11: (11, "Write notes", "Study", "Medium", False, 1),
        12: (12, "Take a phone-free break", "Habit", "Medium", True, 10),
        13: (13, "Cook a healthy dinner", "Home", "High", False, 0),
        14: (14, "Check the budget", "Finance", "High", True, 2),
        15: (15, "Study a new topic", "Study", "High", False, 1),
        16: (16, "Take out the trash", "Home", "Low", True, 5),
        17: (17, "Do stretching", "Health", "Medium", False, 0),
        18: (18, "Update resume", "Work", "High", True, 1),
        19: (19, "Water the plants", "Home", "Medium", False, 3),
        20: (20, "Go to bed on time", "Habit", "High", True, 12)
    }

    db.GetTable("Recordings").Insert(allRecordings)

def loop():
    isEnd = False

    db = Db()

    createDb(db)

    try:
        temp_insertIntoDb(db)
    except Exception as e:
        print("Error: ", e)
        input("Press Enter to continue...")

    menu = MenuFunctions(db)
    numberOfFuncs, menuText = menu.getAllFunctionsNames()

    while not isEnd:
        print("Habit and Task Tracker\n")
        print(f"Menu:\n{menuText}")

        choice = input("Enter the number of the option you want to execute: ")
        try:
            choice_int = int(choice)
            if 1 <= choice_int <= numberOfFuncs:
                Display.clear()

                isEnd, result = menu.execute(choice_int)
                if not isEnd:
                    print(result)
                    Display.pressEnterToContinue()
            else:
                print("Option is invalid")
                Display.pressEnterToContinue()
        except ValueError:
            print("Please enter a valid number")
            Display.pressEnterToContinue()
        except Exception as e:
            print(f"Error: {e}")
            Display.pressEnterToContinue()

        Display.clear()

if __name__ == "__main__":
    loop()