from data.db import table_exists
from data.links import create_links_table, get_filtered_connections
from data.pages import create_pages_table, query_fetch, get_article
from data.dumps import index_xml_dumps
from pathlib import Path
from query.query_processor import QueryProcessor
from query.ui import UI
from query.utils import prompt_success, prompt_fail

SCRIPT_PATH = Path(__file__).resolve()
SCRIPT_DIR = SCRIPT_PATH.parent




class SearchEngine:
    def __init__(self):
        self.ui= UI()
        self.setup()



    def setup(self):
        # Setup DB 
        if not table_exists("pages") or not table_exists("links"):
            create_pages_table()
            prompt_success("Pages table created")
            create_links_table()
            prompt_success("Links table created")
         
        # Index pages
        # TODO Error handlig (file not found)
        index_xml_dumps(SCRIPT_DIR / "data" / "wiki_dumps.xml")

        # TODO Create connections
        # TODO global rank
        

    def run(self):
        self.ui.intro()
        query = self.ui.get_query()

        if query.lower() == "exit":
            self.ui.exit()
            return

        processor = QueryProcessor(query)
        processed = processor.process()

        pages = query_fetch(processed)

        if not pages:
            prompt_fail("No Articles Found on: " + processed)
            print("Search Cancelled")
            return

        # TODO Implement sub_rank
        pages = sorted(pages, key=lambda page: page[4], reverse=True)
        
        # Merge ranked scores wit articles
        articles = {}
        for page in pages:
            articles[page[1]] = page[0]

        selected = self.ui.select_article(choices=articles.keys())

        if selected == "cancel":
            prompt_fail("Search Cancelled")
            return

        self.ui.pager(get_article(title=selected))



