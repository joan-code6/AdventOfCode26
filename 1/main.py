# Problem:
# A list of IDs
# Get the three most common IDs
# Aproach:
# Loop through the IDs (done)
# for each ID set the value in an Array with teh index of the ID one up...
# then we do res = max(arr) and then remove it and loop it three times
f = open("1/input.txt")
lines = f.read().splitlines()

ids = [0]*9999

for line in lines:
    line = int(line) # oh fuck you ruff this shit through me off hte whole time...

    ids[line] = ids[line]+1

# I had no more time so i didnt optimize this part:


res = max(ids)
one = ids.index(res)
ids[one] = 0


res = max(ids)
two = ids.index(res)
ids[two] = 0

res = max(ids)
three = ids.index(res)
ids[three] = 0


print(one, two, three)

print(one * two * three)
