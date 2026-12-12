from Recipes_Chefs_Graph import make_graph_from_json
import networkx as nx
import matplotlib.pyplot as plt
import json


def Recipe_Score(G,chef_name,top_n = 5):
    """Recommend recipes to a chef based on the number of chef -> ingredient -> recipe meta-paths"""
    if chef_name not in G:
        raise ValueError(f"Chef {chef_name} not in graph")


    liked_ingredients = []
    disliked_ingredients = []
    # liked_ingredients = [
    #     v
    #     for u,v,d in G.edges(chef_name,data=True)
    #     if d.get("relationship")=="likes"
    # ]
    for u,v,d in G.edges(chef_name,data=True):
        if d.get("relationship") == "likes":
            liked_ingredients.append(v)
        if d.get("relationship") == "dislikes":
            disliked_ingredients.append(v)
    print(f"Recipe_Score {chef_name} likes:{liked_ingredients}")
    seen_recipes = []
    while (liked_ingredients):
        i = liked_ingredients.pop()
        for u,v in G.edges(i):
            if G.nodes[v]["type"] == "recipe":
                if v in seen_recipes:
                    G.nodes[v][chef_name] += 1
                else:
                    G.nodes[v][chef_name] = 1
                    seen_recipes.append(v)
    while (disliked_ingredients):
            i = disliked_ingredients.pop()
            for u,v in G.edges(i):
                if G.nodes[v]["type"] == "recipe":
                    if v in seen_recipes:
                        G.nodes[v][chef_name] -= 1
                    else:
                        G.nodes[v][chef_name] = -1
                        seen_recipes.append(v)
    print(seen_recipes)
    result = []
    for r in seen_recipes:
        #score for convenience

        #normalize score
        G.nodes[r][chef_name] = (G.nodes[r][chef_name] + G.nodes[r]['convenience']) / G.degree(r)
        print(f"node: {r},  {G.nodes[r]}")
        result.append((r,G.nodes[r][chef_name]))
    result.sort(key = lambda x: x[1])
    return result
    #get ingredients liked by chef (O(E))
      


# def main():
#     G = nx.Graph()
#     make_graph_from_json("nodes.json",G)
#     PeteScores = Recipe_Score(G,"PETE")
#     MorganScores =Recipe_Score(G,"MORGAN")
#     print(PeteScores)
#     print(MorganScores)
#     nx.draw(G, with_labels=True, node_color= "lightblue")
#     plt.show()
# main()