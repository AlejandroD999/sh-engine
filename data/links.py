from .db import connect_to_db
from .pages import get_pages, get_titles 
import sqlite3 
import re

def create_links_table():

    with connect_to_db() as conn:
        cur = conn.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS links (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_id INTEGER NOT NULL,
            target_id INTEGER NOT NULL,
            FOREIGN KEY (source_id) REFERENCES pages(id),
            FOREIGN KEY (target_id) REFERENCES pages(id),
            UNIQUE (source_id, target_id)

        )""")
        
        # TODO Create index (below) after inserting all links (takes more space and time but efficient lookups)
        # cur.execute("CREATE INDEX IF NOT EXISTS idx_links_target ON links(target_id)")

        cur.close()

def insert_links(row_data: list):
    create_links_table()

    if not row_data: 
        print("Error: must provide source_id and target_id")
        return

    with connect_to_db() as conn:
        cur = conn.cursor()
        
        try:
            cur.executemany("INSERT OR IGNORE INTO links (source_id, target_id) VALUES (?, ?)", row_data)

        except sqlite3.IntegrityError as e:
            print(f"Error during DB operation: {e}")
        cur.close()

def normalize_titles(title):
    pass


# TODO Improve: extraction not accurate
def extract_links(article_text: str):
    # TODO Check differences in words e.g -> Humans and Human and Human being <- considered three different
    links_set = set() 

    if not article_text:
        return set() 

    pattern = r'\[\[([^\[\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]'
    PREFIXES = ("file:", "image:", "category:", "template:", "help:", "wikipedia:")
    
    for text in re.finditer(pattern, article_text):
        print(text)
        """
        if text and not text.lower().startswith(PREFIXES):
            links_set.add(text)
        """
    return links

        

    
    return links_set 

def form_links():

    # Get page data
    print("Getting data...")
    pages = get_pages() 
    title_to_id = {row['title']: row['id'] for row in get_titles()} 

    # (source_id, target_id) rows
    print("Forming Links...")
    rows = []
    for page in pages:
        for link in extract_links(page['text']):
            target_id = title_to_id.get(link)
            if target_id and target_id != page['id']: 
                rows.append([page['id'], target_id]) 

    print("Inserting Links")
    insert_links(rows)
    print("Successfully formed links")

def get_connections():
    create_links_table()

    print("Getting connections...")
    with connect_to_db() as conn:
        cur = conn.cursor()
        
        cur.execute("SELECT source_id, target_id FROM links")
        links = cur.fetchall()

        cur.close()
    print("Connections retrieved")
    return links

def get_filtered_connections(pages_id: list):

    if not pages_id:
        print("Connection fetch failed: provide pages_id")
        return

    placeholder = ','.join(['?'] * len(pages_id))
    query = f"SELECT source_id, target_id FROM links WHERE source_id IN ({placeholder})"

    with connect_to_db() as conn:
        cur = conn.cursor()
        cur.execute(query, tuple(pages_id))
        links = cur.fetchall()
        cur.close()

    return links
    

        

       










