f = open("2/input.txt")
inst = list(f.read())
instindex = 0

map = list("roygbv") * 999999
currentmapindex = 1
lastsuccessfulwaypointindex = 0



oldinput = inst
newinput = []
currentcolor = 6
trueindex = 0

#  4 = v, 5 = r, 6 = o
colorindex = list("roygbvroygbvroygbv")
getcurrentcolor = colorindex[currentcolor]

def findnewcolor():
    colors = "roygbv"
    currentindex = colors.index(getcurrentcolor)

    bestdistance = 0
    bestcolor = None

    for color in inst:
        distance = (colors.index(color) - currentindex) % 6

        if distance == 0:
            distance = 6

        if distance > bestdistance:
            bestdistance = distance
            bestcolor = color
    return bestcolor

while True:
    # Part two:
    # take current color, add it to a new inst array (and remove them from old one) then run alg for the next furthest color then set that color as the current color and let while repeat. Break when no more chars in old array
    # for loop through all instances of the color

    for color in range(oldinput.count(getcurrentcolor)):
        oldinput.remove(getcurrentcolor)
        newinput.append(getcurrentcolor)
    res = findnewcolor()
    if res == None:
        break

    getcurrentcolor = res
    # print(res)
    # print("nope")
    # print(newinput)
    # print(oldinput)
print("got out")

inst = newinput

while True:
    # check for end

    # check if were on an correct waypoint
    if inst[instindex] == map[currentmapindex]:
        lastsuccessfulwaypointindex = currentmapindex
        instindex+=1
    currentmapindex+=1
    if instindex == len(inst):

        print("exiting while loop")
        break

print("WE DID IT!")

print(lastsuccessfulwaypointindex)
