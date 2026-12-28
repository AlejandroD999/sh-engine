from blessed import Terminal
from datetime import datetime
import html
from query.utils import prompt_success, prompt_fail
import questionary
import re

# TODO ? Turn headers into function (self.term.reverce(self.term.center(...)))

class UI():
    def __init__(self):
        self.term = Terminal() 


    def clear(self):
        print(self.term.home + self.term.clear)

    def intro(self):
        self.clear()
        print(self.term.set_window_title("Sh-engine"))
        print(self.term.reverse(self.term.center("Sh-Engine")))
        print("Sh-engine is a search engine to find Wikipedia articles related to a query.")
        print("The output from this engine\n")
        print("Text adapted from the Wikipedia article '[title]' ([link]), by Wikipedia contributors, licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Markup removed.")
        print(self.term.cornsilk("\nType query below to begin your search"))
        print("Type exit to leave")

            
    def get_query(self):
        return input(self.term.bold("\nSearch: "))

    def select_article(self, choices):
        if not choices:
            return

        print(self.term.dim("\nselect an article for more"))
        selected = questionary.select(
                f"Articles Found ({len(choices)})",
                choices=list(choices) + ["cancel"]
                ).ask()

        return selected

    def clean_page(self, page_text):
        # Prepare article: turn links readable, remove confusing
        # TODO Turn links into readable (not actual links just words)

        if not page_text:
            prompt_fail("Page not provided")
            return

        links_pattern = r"\[\[(?:[^\[\]|]*\|)?([^\[\]|]*)\]\]"
        media_pattern = r"(?i)\[\[:?(?:File|Image|Media|Category):(?:[^\[\]]|\[\[[^\[\]]*\]\])*\]\]"
        bold_pattern = r"'''(.*?)'''"
        italic_pattern = r"''(.*?)''"
        ref_pattern = r"/<ref\b[^>]*\/>|<ref\b[^>]*>[\s\S]*?<\/ref\s*>"
        dash_pattern = r"\{\{\s*ndash\s*\}\}"

        # Turn links into regular text 
        phase_1_text = re.sub(links_pattern, r"\g<1>", page_text)
        # Erase media text
        phase_2_text = re.sub(media_pattern, "", phase_1_text)
        # Match bold font
        phase_3_text = re.sub(bold_pattern, self.term.bold(r"\g<1>"), phase_2_text)
        # Match italic font
        phase_4_text = re.sub(italic_pattern, self.term.italic(r"\g<1>"), phase_3_text)
        # Clean references (external links)
        phase_5_text = re.sub(ref_pattern, "", phase_4_text)
        # Parse ndash
        phase_6_text = re.sub(dash_pattern, "\u2013", phase_5_text)
        # Clean html 
        phase_7_text = html.unescape(phase_6_text)
        phase_8_text = phase_7_text.replace("xa0", " ")





        return phase_8_text 
        
    def pager(self, page):

        page_text = self.clean_page(page[3])

        if not page:
            prompt_fail("Page not provided")
            return


        offset = 0
        last_size = None
        lines = []
        top_margin = 3

        with self.term.fullscreen(), self.term.cbreak(), self.term.hidden_cursor():
            print(self.term.home + self.term.reverse(self.term.center(page[1])))
            obj = datetime.fromisoformat(page[2])
            date = obj.strftime("%m-%d-%Y")
            print(self.term.rjust("Date:" + date))

            while True:
                height = self.term.height - 1

                # Wrap page
                if last_size != (self.term.width, self.term.height):
                    lines = self.term.wrap(page_text, width=self.term.width)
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
    def exit(self):
        pos = self.term.get_location()
        height = self.term.height 
        self.clear()
        with self.term.fullscreen(), self.term.cbreak(), self.term.hidden_cursor():
            while True:
                print(self.term.home + self.term.reverse(self.term.center("Exit")))

                print(self.term.move_xy(0, height // 3) + self.term.center("Thank you for supporting this project!"))
                print(self.term.center("Hope you had a sucessful research"))
                print(self.term.center("Regards, MoltenDev"))
                print(self.term.move_xy(0, height - 1) + self.term.reverse(("Press (q) to exit").ljust(self.term.width)),
                      end="", flush=True)

                key = self.term.inkey(timeout=0.2)

                if not key:
                    continue
                if key == 'q':
                    break
