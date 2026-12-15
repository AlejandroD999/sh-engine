from engine import SearchEngine
from data.index_dumps import index_to_db

"""
parser = setup_parser()
parsed = parse(parser)

shen = SearchEngine(parsed.query)
"""
# engine = SearchEngine("humans")
fake_pages = [
        {"title": "this is a test file",
         "timestamp": "None",
         "text": "Bla bla Bla"},
        {"title": "Wikipedia: A wiki category",
         "timestamp": "None",
         "text": ""},
         {"title": "Category: Pizzita",
          "timestamp": "None",
          "text": ""}
        ]

index_to_db(fake_pages)
