from blessed import Terminal

class UI():
    def __init__(self, terminal):
        self.term = terminal


    def clear(self):
        print(self.term.home + self.term.clear)

    def intro(self):
        self.clear()
        print(self.term.reverse(self.term.center("Sh-Engine")))
        print("Write a query to find matching articles")
        print("")

    def get_input(self):
        return input(self.term.bold("Search: "))

    def print_articles(self, articles):
        pass

if __name__ == "__main__":
    ui = UI(Terminal())
    ui.intro()
    ui.get_input()
