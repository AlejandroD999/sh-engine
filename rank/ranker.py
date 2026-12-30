from data.pages import get_ids, update_scores
from data.links import get_connections
from query.utils import prompt_fail
import networkx as nx

def page_rank(connections):

    if not connections:
        return 
    page_ids = get_ids()
    
    graph = nx.DiGraph()

    graph.add_nodes_from(page_ids)
    graph.add_edges_from(connections)

    return nx.pagerank(graph, alpha=0.85)

# Ranks pages globally, score saved on db
def global_rank():
    conns = get_connections()

    page_score = page_rank(conns)

    update_scores(page_score)

def sub_rank(self, query, matching_articles):
    # TODO Add checks to increase / decrease score
    # score relative to size of pagerank
    # Make according to quey
    # matching_articles are db filtered articles 
    pass
