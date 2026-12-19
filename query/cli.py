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

    def pager(self, text):
        # TODO Prepare article: turn links readable, remove confusing
        if not text:
            print("Page text not provided")
            return

        offset = 0
        last_size = None
        lines = []
        top_margin = 3

        with self.term.fullscreen(), self.term.cbreak(), self.term.hidden_cursor():
            print(self.term.home + self.term.reverse(self.term.center(text[1])))
            obj = datetime.fromisoformat(text[2])
            date = obj.strftime("%m-%d-%Y")
            print(self.term.rjust("Date:" + date))

            while True:
                height = self.term.height - 1

                # Wrap text
                if last_size != (self.term.width, self.term.height):
                    lines = self.term.wrap(text[3], width=self.term.width)
                    last_size = (self.term.width, self.term.height)

                # Clamp
                max_offset = max(0, len(lines) - height)
                offset = max(0, min(offset, max_offset))

                # Draw
                for row in range(height):
                    idx = offset + row
                    line = lines[idx] if idx < len(lines) else ""
                    print(self.term.move_xy(0, row + top_margin) + line + self.term.clear_eol, end='')

                pct = 100 if max_offset == 0 else offset * 100 // max_offset
                

                status = f"lines {offset+1} of {min(offset+height, len(lines))}/{len(lines)}  {pct}%  (q to quit)"
                print(self.term.move_xy(0, height) + self.term.reverse(status.ljust(self.term.width)),
                      end="", flush=True)

                key = self.term.inkey(timeout=0.2)

                if not key:
                    continue
                
                if key == "q":
                    break
                elif key in ('k',) or key == 'KEY_UP':
                    offset -= 1

                elif key in ('j',) or key == 'KEY_DOWN':
                    offset += 1

'''
# Header
print(self.term.home + self.term.clear, end='')
print(self.term.reverse(self.term.center(data[1])))

datetime_obj = datetime.fromisoformat(data[2])
date = datetime_obj.strftime("%m-%d-%Y")
print(self.term.rjust("Date: " + date))
'''

if __name__ == "__main__":
    ui = UI(Terminal())
    ui.intro()
    ui.get_input()
