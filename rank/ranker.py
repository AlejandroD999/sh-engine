from data.pages import get_ids
from data.links import get_connections
import networkx as nx

# TODO Make demo pagerank (don't remake the wheel)
#   - When finishing, make own if needed
# demo: use pagerank class from networkx

def page_rank(connections):
    # TODO Improve ranking: all pages have same score

    if not connections:
        return 
    page_ids = get_ids()
    
    graph = nx.DiGraph()

    graph.add_nodes_from(page_ids)
    graph.add_edges_from(connections)

    return nx.pagerank(graph, alpha=0.85)

def submit_scores(scores):
    pass 

# Executes process of ranking
def rank():
    conns = get_connections()
    # TODO Increase methods of scoring 
    score = page_rank(conns)

    return score
