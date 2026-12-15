from data.links import get_filtered_connections
from data.pages import query_fetch
from query.query_processor import QueryProcessor
from rank.ranker import sub_rank

class SearchEngine:
    def __init__(self, query):
        self.query = query

        # Remove after testing
        self.run()

    def run(self):
        processor = QueryProcessor(self.query)
        processed = processor.process()

        # TODO Grab articles based on query
        pages = query_fetch(processed)
        pages_id = [row[0] for row in pages]

        # TODO Rank articles
        filtered_connections = get_filtered_connections(pages_id)
        ranked = sub_rank(filtered_connections)

        # TODO Return top articles (Maybe title of top 20)
        articles = {}
        for page in pages:
            if page[0] in ranked:
                articles[page[4]] = page[1]
        
        for item in articles.items():
            print(item)


