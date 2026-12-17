from data.links import get_filtered_connections
from data.pages import query_fetch, get_article
from query.query_processor import QueryProcessor
from query.cli import UI
from rank.ranker import sub_rank

class SearchEngine:
    def __init__(self):
        self.ui= UI()

        # Remove after testing
        self.run()

    def run(self):
        self.ui.intro()
        query = self.ui.get_input()

        processor = QueryProcessor(query)
        processed = processor.process()

        pages = query_fetch(processed)

        if not pages:
            print("No Articles Found on:", query)
            print("Search Cancelled")
            return
        pages_id = [row[0] for row in pages]

        # Rank 
        filtered_connections = get_filtered_connections(pages_id)
        ranked = sub_rank(filtered_connections)

        # Merge ranked scores wit articles
        articles = {}
        for page in pages:
            _id = page[0]
            if _id in ranked:
                articles[page[1]] = ranked[_id]
        
        selected = self.ui.select_article(choices=articles.keys())

        if selected == "cancel":
            print("Search Cancelled")
            return

        self.ui.print_article(get_article(title=selected))



