import igraph as ig

edges = [
    ("Alice", "Bob"), 
    ("Alice", "Charlie"), 
    ("Bob", "David"), 
    ("Charlie", "David"), 
    ("Charlie", "Eve")
]

# Create the graph (Directed=False makes it Undirected)
g = ig.Graph.TupleList(edges, directed=False)

# Add weights to edges (Papers co-authored)
g.es["weight"] = [3, 2, 1, 4, 1]

# Display basic info (similar to print(graph) in R)
print(g)