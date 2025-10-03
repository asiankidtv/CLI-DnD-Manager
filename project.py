import random
import sys
import csv
import re

class entity:
    def __init__(self, name, role, health, inv):
        self.health = health
        self.inv = inv
        self.name = name
        self.role = role

    @property
    def health(self):
        return self._health

    @health.setter
    def health(self, health):
        if not health or type(health) != int or health < 0:
            raise ValueError("Invalid Health")
        else:
            self._health = health

    @property
    def inv(self):
        return self._inv

    @inv.setter
    def inv(self, inv):
        if type(inv) != list:
            raise ValueError("Invalid Inventory")
        else:
            self._inv = inv

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if name:
            self._name = name
        else:
            raise ValueError("No Name Provided")

    @property
    def role(self):
        return self._role

    @role.setter
    def role(self, role):
        if role:
            self._role = role
        else:
            raise ValueError("No role provided")

def main():
    while True:
        print("Type Command or -h for help!")
        command = input("Command: ")
        try:
            command, params = command.split(" ", 1)
        except ValueError:
            params = ""

        match command.lower():
            case "roll" | "1":
                print(f"\nRolled a {roll(params)}\n")
            case "characters" | "2":
                players = getplayers()
                try:
                    for i in range(len(players)):
                        print(f"{players[i]}\n")
                except TypeError:
                    ...
            case "create":
                errormsg = createcharacter()
                if errormsg:
                    print(errormsg)

            case "-h" | "--help":
                help()
            case "exit":
                sys.exit("Program Closed")
            case _:
                info = characterinfo(command)
                for line in info:
                    print(line)
                if len(info) > 1:
                    print("Type command to edit character or exit to exit character edits or exit to return to main menu.")
                    editcommand = input("Command: ")
                    newedits = charactereditmenu(editcommand, command)

                    with open("players.csv", 'w') as file:
                        writer = csv.DictWriter(file, fieldnames=["name", "class", "health", "inventory"])
                        writer.writeheader()
                        writer.writerows(newedits)

def roll(n):
    if n.isnumeric():
        return random.randrange(1, int(n))
    else:
        raise ValueError("Invalid type of dice.")

def help():
    with open("help.txt", 'r') as file:
        text = file.readlines()
        print()
        for line in text:
            print(line, end="")
        print()

def getplayers(filename="players.csv"):
    players = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for line in reader:
            players.append({"name": line["name"], "class": line["class"]})

        if players != []:
            for i in range(len(players)):
                players[i] = (f"{i+1}. {players[i]["name"]} - {players[i]["class"]}")
            print("\nType 'create' to create more characters")
            print("Type the name of a character for more information.")
            return players
        else:
            print("No Characters found. Type 'create' to create a new character\n")

def createcharacter():
    name = input("Name: ")
    role = input("Class: ")
    maxHp = input("Max HP: ")
    inv = input("Inventory (Use commas to seperate items): ")

    try:
        newcharacter = entity(name, role, int(maxHp), [item for item in inv.split(", ")])
    except ValueError:
        return "No number provided for HP."

    with open("players.csv", 'a') as file:
        writer = csv.DictWriter(file, fieldnames=["name", "class", "health", "inventory"])
        writer.writerow({"name": newcharacter.name, "class": newcharacter.role, "health": newcharacter.health, "inventory": newcharacter.inv})

def characterinfo(name):
    info = []

    if name == None:
        info.append("No Character name provided.")

    with open("players.csv", 'r') as file:
        reader = csv.DictReader(file)
        for line in reader:
            if name.lower() == line["name"].lower():
                info.append(f"\nName: {line["name"]}")
                info.append(f"Class: {line["class"]}")
                info.append(f"Health: {line["health"]}")
                info.append(f"Inventory: {line["inventory"]}\n")
        if info == []:
            info.append("No Character found with that name.")
    return info

def charactereditmenu(command, character):
    with open("players.csv", 'r') as file:
        reader = csv.DictReader(file)
        lines = list(reader)

        match command.lower():
            case "dmg" | "damage":
                health = input("How much Health to take away? ")
                for line in lines:
                    if line["name"] == character:
                        newhealth = int(line["health"]) - int(health)
                        line["health"] = newhealth
            case "heal":
                health = input("How much Health to add? ")
                for line in lines:
                    if line["name"] == character:
                        newhealth = int(line["health"]) + int(health)
                        line["health"] = newhealth
            case "additem":
                item = input("Name of item to add: ")
                for line in lines:
                    if line["name"] == character:
                        invlist = getinv(line)
                        invlist.append(item)
                        line["inventory"] = invlist
            case "removeitem":
                item = input("Name of item to remove (Case-Sensitive): ")
                for line in lines:
                    if line["name"] == character:
                        invlist = getinv(line)
                        try:
                            invlist.remove(item)
                            line["inventory"] = invlist
                        except ValueError:
                            print("Could not find item.")
        return lines

def getinv(line):
    invlist = []
    items = re.findall(r"\w[\w| ]+", line["inventory"])
    if items:
        for i in range(len(items)):
            invlist.append(items[i])
    return invlist

if __name__ == "__main__":
    main()
