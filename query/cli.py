from blessed import Terminal

class UI():
    def __init__(self, terminal):
        self.term = terminal

    def clear(self):
        print(self.term.clear())

if __name__ == "__main__":
    ui = UI(Terminal())
    ui.clear()
