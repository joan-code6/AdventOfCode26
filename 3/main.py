# !!!!!!!!!!!!!!!!!!!
# NOT WORKING
# try2.py is working!
# !!!!!!!!!!!!!!!!!!!



# - row / column
#
# start with first row and go char for char counting up the trees

f = open("3/input.txt")
input = f.read().splitlines()

totalTreePatternsCoords = []
tmptreecoords = []
# IMPORTANT: y, x
# it irritating but it better that way bc input also requires that schema
#
# y
# y
# y
#   x x x
currentLineIndex = 0

# Main discover loop
while True:

    # Check if there are any more # in the input and if not exit
    if input.count("#") == 0:
        break

    # 1
    # Step one check for # in currentLine if none found increase currentLine and do nothing.
    # We need at least two # in the line bc else its
    if input[currentLineIndex].count("#") > 1:

        # Store
        tmptreecoords.append([currentLineIndex, input[currentLineIndex].index("#")])

        # 2
        # loop through all lines and check if # is the char of thats line char at tmptreecoords x at
        # Because this is a loop we can later down the line if it doesnt work out for one of the points just backtrack easily
        for line in range(len(input)):

            # 2.2
            # Check if there are two # in the line since we need two for it to work
            #
            # and
            #
            # check if theres an # in the column of the tmptreecoords first #
            if input[line].count("#") > 1 and input[line][tmptreecoords[0][1]] == "#":

                # now that this worked out we can store the value of the second coord
                tmptreecoords.append([line, tmptreecoords[0][0]])

                # Now go to upper right cornor

                for column in range(len(input[currentLineIndex])):
                    if input[currentLineIndex][column] == "#" and input[tmptreecoords[1][0]][column] == "#":


                        print("MATCH")

                        # store values bc its a match
                        tmptreecoords.append([currentLineIndex, column])
                        tmptreecoords.append([tmptreecoords[1][0], column])
                        # append tree
                        totalTreePatternsCoords.append(tmptreecoords.copy())

    # clear tmptreecoords for next loop
    tmptreecoords.clear()
    currentLineIndex =+ 1







# # storing results
# tmptreecoords.append([line, [tmptreecoords[0][0]]])
# # check for # in the currentline again after the first #
# # We need to do this since there needs to be a second one too
# # nvm im gonna comment this out and instead move this check before the one ontop and make this 2.2 and the current 2.2 2.3
# if input[currentLineIndex].split()[tmptreecoords[1][0]] == "#":
