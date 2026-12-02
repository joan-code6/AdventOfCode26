# Problem:
# A list of IDs
# Get the three most common IDs
# Aproach:
# Loop through the IDs (done)
# for each ID set the value in an Array with teh index of the ID one up...
# then we do res = max(arr) and then remove it and loop it three times

run = 2 # select this for task one or task two


f = open("1/input.txt")
lines = f.read().splitlines()

ids = [0]*9999
for line in lines:
    line = int(line) # oh fuck you ruff this shit through me off hte whole time...
    ids[line] = ids[line]+1

if run == 1:
    print("run 1")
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
elif run == 2:
    print("run 2")


    for i in range(ids.count(0)):
        lastzero = ids.index(0)
        print(ids[lastzero])
        ids[lastzero] = 99999
        print(ids[lastzero])

    res = min(ids)
    one = ids.index(res)
    ids[one] = 10000000


    res = min(ids)
    two = ids.index(res)
    ids[two] = 10000000

    res = min(ids)
    three = ids.index(res)
    ids[three] = 10000000

    print(one, two, three)

    print(one * two * three)

else:

    print("Bro select a run!")
