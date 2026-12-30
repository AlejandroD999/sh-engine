from data.links import get_filtered_connections
from data.pages import query_fetch, get_article
from data.index_dumps import index 
from query.query_processor import QueryProcessor
from query.ui import UI
from query.utils import prompt_success, prompt_fail

class SearchEngine:
    def __init__(self):
        self.ui= UI()

        # Remove after testing
        self.run()

    def init(self):
        # TODO Check if existing data (has_data)
        # TODO index pages
        # TODO Create connections
        # TODO global rank
        pass
        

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



