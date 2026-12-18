from blessed import Terminal
from datetime import datetime
import questionary

class UI():
    def __init__(self):
        self.term = Terminal() 


    def clear(self):
        print(self.term.home + self.term.clear)

    def intro(self):
        self.clear()
        print(self.term.set_window_title("Sh-engine"))
        print(self.term.reverse(self.term.center("Sh-Engine")))
        print("Write a query to find matching articles")
        print("")

    def get_input(self):
        return input(self.term.bold("Search: "))

    def select_article(self, choices):
        if not choices:
            return

        print(self.term.dim("\nselect an article for more"))
        selected = questionary.select(
                f"Articles Found ({len(choices)})",
                choices=list(choices) + ["cancel"]
                ).ask()

        return selected

    def print_article(self, data):
        self.clear()
        print(self.term.reverse(self.term.center(data[1])))
        datetime_obj = datetime.fromisoformat(data[2])
        date = datetime_obj.strftime("%m-%d-%Y")
        print(self.term.rjust("Date: " + date))




if __name__ == "__main__":
    ui = UI(Terminal())
    ui.intro()
    ui.get_input()
