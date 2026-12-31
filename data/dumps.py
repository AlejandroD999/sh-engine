from data.pages import insert_page
import xml.etree.ElementTree as ET

ns = "{http://www.mediawiki.org/xml/export-0.11/}"

def extract_xml_data(root, prefix):
    page_data = [] 
    for page in root.findall(f"{prefix}page"):
        title = page.find(f"{prefix}title")
        
        revision = page.find(f"{prefix}revision")

        timestamp = revision.find(f"{prefix}timestamp")
        text = revision.find(f"{prefix}text")
        
        page_data.append(
                {"title": title.text, "timestamp": timestamp.text, "text": text.text}
                )

    print("XML Data Extracted")
    return page_data

def index_to_db(pages):
    count = 0
    PREFIXES = ("file:", "image:", "category:", "template:", "help:", "wikipedia:")

    if len(pages) < 1:
        print("Indexing error: pages not provided")
        return
    
    for page in pages:
        if page['title'].lower().startswith(PREFIXES):
            print("Found prefix:", page['title'])
            continue

        insert_page(
                title=page['title'], 
                timestamp=page['timestamp'], 
                text=page['text']
                )

        count += 1
        print("Pages Indexed:", count)
    

def index_xml_dumps(file_location):
    tree = ET.parse(file_location)
    root = tree.getroot()

    pages = extract_xml_data(root, ns)

    index_to_db(pages)

if __name__ == "__main__":
    index()




