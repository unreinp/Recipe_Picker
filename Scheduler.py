    
#Goal state is to schedule 
import json
import networkx as nx
import matplotlib.pyplot as plt
from Recipe_Ranker import Recipe_Score
from Recipes_Chefs_Graph import make_graph_from_json, drawKG
DAYS = [
    "MONDAY", "TUESDAY", "WEDNESDAY",
    "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"
]
class chef:
    def __init__(self,name,schedule):
        self.name = name
        self.schedule = schedule

def assign_days(sourcefile,startdate = "today", period = 7,meals=4):
    with open(sourcefile,'r') as file:
        data = json.load(file)
    #INitial state, Chefs with days marked free, Empty time period
    chef_schedules = dict()
    chefs = []
    for node in data['chefs']:
        chef = node["name"].upper()
        days = [s.upper() for s in node["schedule"]]
        chef_schedules[chef]= days
        chefs.append(chef)
    used_days = set()
    assignments = dict()
    print(f"Chefs: {chefs} , Schedules {chef_schedules}")
    def dfs (chef_index,used_days):
        #figure out what to do when meals is odd
        if len(used_days) == meals:
            return assignments
        chef = chefs[chef_index]
        for day in chef_schedules[chef]:
            if day not in used_days:
                if chef in assignments:
                    assignments[chef].append(day)
                else:
                    assignments[chef] = [day]
                    
                next_chef = switchindex(chef_index,len(chefs)-1)
                result = dfs(next_chef,used_days | {day})
                if result is not None:
                    return result

                assignments[chef].pop()
        return None

    return dfs(0,used_days)

def print_menu(assignments):
    schedule= dict()
    for day in DAYS:
        schedule[day] = None
    for n in assignments:
        schedule[n[0]] = n[1],n[2]
        print(f"on {n[0]} {n[1]} is making {n[2]}")
    print(f"schdule is a {type(schedule)} it looks like this {schedule}")
    with open("Schedule.txt","w") as file:
        print("*** Schedule for This Week ***\n",file=file)
    for day in DAYS:
        if schedule[day] == None:
            pass
        else:
            with open("Schedule.txt","a") as file:
                print(f"on {day}, {schedule[day][0]} is making {schedule[day][1]}",file=file)
def switchindex(i,max):
    if i == max:
        return 0
    else:
        return i+1
    
def main():
    G = nx.Graph()
    make_graph_from_json("nodes.json",G)
#    PeteScores = Recipe_Score(G,"PETE")
#    MorganScores =Recipe_Score(G,"MORGAN")
    drawKG(G)
    chef_days = assign_days("nodes.json")
    print(chef_days)
    assignments = []
    used_recipes = set()
    for chef,days in chef_days.items():
        Recipes = Recipe_Score(G,chef)
        for day in days:
            dinner = Recipes.pop()
            while dinner in used_recipes:
                dinner = Recipes.pop()
            
            assignments.append([day,chef, dinner])
            used_recipes.add(dinner)
    print_menu(assignments)
        

        
   # nx.draw(G, with_labels=True, node_color= "lightblue")
   #plt.show()
main()




# def assign_days(employee1, employee2):
#     employees = [employee1, employee2]
#     assignments = [[], []]

#     def dfs2(employee_index, used_days):
#         # CHANGE Goal state: both employees have two days 
#         if employee_index == 2:
#             return assignments if all(len(a) == 2 for a in assignments) else None

#         # Move to next employee when two days are assigned
#         if len(assignments[employee_index]) == 2:
#             return dfs2(employee_index + 1, used_days)

#         # Explore available days
#         for day in employees[employee_index]:
#             if day not in used_days:
#                 assignments[employee_index].append(day)

#                 result = dfs2(employee_index, used_days | {day})

#                 if result is not None:
#                     return [a.copy() for a in result]

#                 # Backtrack
#                 assignments[employee_index].pop()

#         return None

#     return dfs2(0, set())


