f = open("2/input.txt")
inst = list(f.read())
instindex = 0

map = list("roygbv") * 999999
currentmapindex = 0
lastsuccessfulwaypointindex = 0

print(map[currentmapindex])
# we go with inst[index] and then check against current map index
#
# inst = y currentmapindex 0
# move
#

def debug():
    print("--------------------------------------")
    print(len(inst))
    print(inst[instindex], map[currentmapindex])
    print(currentmapindex)
    print(instindex)

while True:
    # Part two:
    # take current color, add it to a new inst array (and remove them from old one) then run alg for the next furthest color then set that color as the current color and let while repeat. Break when no more chars in old array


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
