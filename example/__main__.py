"""Room picker. Only the simulated directory can supply rooms."""
import json
from zipfile import ZipFile
import sys


class Directory:
    def __init__(self):
        with ZipFile(sys.argv[0]) as app:
            self.rooms = json.loads(app.read("rooms.json"))
        if not self.rooms or any(not isinstance(n, str) or type(c) is not int or c < 1
                                 for n, c in self.rooms.items()):
            raise ValueError("Invalid room directory")
        self.online = True

    def select(self, name):
        if not self.online:
            return "Directory offline. Enter online to reconnect."
        for room in self.rooms:
            if name.casefold() == room.casefold():
                return room
        return "Unknown room. Enter list to see rooms."


def main():
    directory = Directory()
    saved, draft = "None", None
    print("Room picker | Practice only | Enter help for commands")
    for line in sys.stdin:
        command, _, value = line.strip().partition(" ")
        command = command.lower()
        if command == "quit":
            return
        if command == "help":
            print("list | choose NAME | confirm | cancel | status | offline | online | quit")
        elif command == "list":
            print(", ".join(f"{name} seats {size}" for name, size in directory.rooms.items())
                  if directory.online else "Directory offline. Enter online to reconnect.")
        elif command == "choose":
            room = directory.select(value)
            if room in directory.rooms:
                draft = room
                print(f"Review {draft}. Enter confirm or cancel.")
            else:
                print(room)
        elif command == "confirm" and draft:
            result = directory.select(draft)
            if result == draft:
                saved, draft = draft, None
                print(f"Selected {saved}.")
            else:
                print(result)
        elif command == "cancel":
            draft = None
            print("Draft cleared.")
        elif command == "status":
            print(f"Selected {saved} | Draft {draft or 'None'}")
        elif command in ("offline", "online"):
            directory.online = command == "online"
            print(f"Directory {command}.")
        else:
            print("Choose a room first." if command == "confirm" else "Enter help for commands.")


if __name__ == "__main__":
    main()
