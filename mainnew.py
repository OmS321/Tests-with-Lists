vegetables = ["carrot", "asparagus", "spinach", "brocolli", "tomato"]
newlist = []
exclusionaryList = []

[newlist.append(x) for x in vegetables if "a" in x]
[exclusionaryList.append(t) for t in vegetables if "a" not in t]        

print("These veggies have 'a': ", newlist)
print("And this veggie doesn't: ",exclusionaryList)