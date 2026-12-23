from data.pages import get_ids, update_scores
from data.links import get_connections
from query.utils import prompt_fail
import networkx as nx

# TODO Make demo pagerank (don't remake the wheel)
#   - When finishing, make own if needed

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

# Rank according to user query
def sub_rank(conns):

    if not conns:
        prompt_fail("Failed rank: connections not found")

    page_score = page_rank(conns)
    # TODO Increase methods of scoring 

    return page_score
