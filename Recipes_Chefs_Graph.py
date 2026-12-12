import networkx as nx
import matplotlib.pyplot as plt
import json
import math
import textwrap

def make_graph_from_json(filename,G):
    with open(filename,'r') as file:
        data = json.load(file)
    G.add_node("CHEF")
    G.add_node("RECIPE")
    for node in data['chefs']:
        chef = node["name"].upper()
        G.add_node(chef,type = "chef")
        G.add_edge(chef, "CHEF", relationship = "is a")
        for ingredient in node["likes"]:
            ingredient = ingredient.upper()
            G.add_node(ingredient,type="ingredient")
            G.add_edge(chef,ingredient,relationship ="likes")
        for ingredient in node["dislikes"]:
                    ingredient = ingredient.upper()
                    G.add_node(ingredient,type="ingredient")
                    G.add_edge(chef,ingredient,relationship ="dislikes")
    for node in data['recipes']:
        recipe = node['name'].upper()
        G.add_node(recipe,type = "recipe",convenience = 0)
        G.add_edge(recipe, "RECIPE", relationship = "is a")
        for ingredient in node["ingredients"]:
                    ingredient = ingredient.upper()
                    G.add_node(ingredient,type="ingredient")
                    G.add_edge(recipe,ingredient,relationship ="uses")
    for node in data['categories']:
         category = node['category'].upper()
         G.add_node(category,type="category")
         for member in node["members"]:
              member = member.upper()
              G.add_edge(member,category,relationship= "is a")
    G.add_node("HOUSE", type= "place")
    for node in data['house']:
        for member in node ["ingredients"]:
            member = member.upper()
            G.add_node(member,type="ingredient")
            G.add_edge("HOUSE",member,relationship ="has")
    for u,v,d in G.edges("HOUSE", data = True):
        print(f" loop 1 ingredient type? {v} has? {d.get("relationship")})")
        for ingredient, node, data in G.edges(v, data = True):
            if data.get("relationship")== "uses":
                 G.nodes[node]['convenience'] += 1
                 print(f"{node} {G.nodes[node]}")
                
def drawKG(G):

    
    labels = {
        node: "\n".join(textwrap.wrap(node, width=12))
        for node in G.nodes()
    }   
    node_sizes = [
    100 + math.sqrt(G.degree(node)) * 100 for node in G.nodes()
    ]
    # Map node types to colors
    node_color_map = {
        "chef": "lightblue",
        "recipe": "lightgreen",
        "ingredient": "orange",
        "category": "pink"
    }

    # Map edge relationships to colors
    edge_color_map = {
        "is a": "gray",
        "likes": "green",
        "dislikes": "red",
        "uses": "blue"
    }

    # Generate a color for each node
    node_colors = [
        node_color_map.get(G.nodes[node].get("type"), "lightgray")
        for node in G.nodes()
    ]

    # Generate a color for each edge
    edge_colors = [
        edge_color_map.get(G.edges[edge].get("relationship"), "black")
        for edge in G.edges()
    ]

    # Draw graph
    pos = nx.spring_layout(
        G,
        k=.8,          # Distance between nodes
        iterations=200, # Number of layout iterations
        seed=42         # Keeps layout consistent
    )
    nx.draw(
        G,
        pos=pos,
        node_color=node_colors,
        edge_color=edge_colors,
        node_size=node_sizes,
        font_size=4,
        width=1.5

    )
    nx.draw_networkx_labels(
          G,
          pos,
          labels = labels,
          font_size = 5,
          font_weight = "bold"
    )
    plt.savefig("knowledgegraph.png", dpi=300, bbox_inches="tight")



# def main():
#      G = nx.Graph()
#      make_graph_from_json("nodes.json", G)
#      drawKG(G)

#main()













