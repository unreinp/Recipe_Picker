# Recipe_Picker
CIS603 project File for Peter Unrein


Run this file by initiating Scheduler.py. 

To see how the knowledge graph is built out look at "nodes.json" and "Recipe_Chefs_Graph".

Recipe_Ranker.py contains the methods used to score each recipe for each chef with exception to the "convenience" score which is determined when the graph is initialized and then used when scoring per chef.

To try updating the graph make changes to "nodes.json". changes should be pretty straight-forward.

knowledgegraph.png is drawn every time scheduler.py is run by calling drawKG(G)

Schedule.txt shows the schedule that gets produced, each recipe is printed with it's score