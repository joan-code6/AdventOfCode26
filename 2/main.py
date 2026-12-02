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
