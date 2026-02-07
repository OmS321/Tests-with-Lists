vegetables = ["carrot", "asparagus", "spinach", "brocolli", "tomato"] 
newlist = []
exclusionaryList = []
for x in vegetables:
    if "a" in x:
        newlist.append(x)
        
for t in vegetables:
     if "a" not in t:
        exclusionaryList.append(t)

print("These veggies have 'a': ", newlist)
print("And this veggie doesn't: ",exclusionaryList)