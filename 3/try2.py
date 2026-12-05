f = open("3/input.txt")
input = f.read().splitlines()

totalTreePatternsIndex = 0


for currentRowIndex, currentrow in enumerate(input):
    if currentRowIndex == len(input):
        break
    for currentCharIndex, currentchar in enumerate(currentrow):
        if currentchar == "#":
            for possibleSecondCharIndex, possibleSecondChar in enumerate(
                currentrow[currentCharIndex + 1 :], start=currentCharIndex + 1
            ):
                if possibleSecondChar == "#":
                    tmpmathgetdiff = (
                        currentRowIndex + possibleSecondCharIndex - currentCharIndex
                    )
                    if (
                        tmpmathgetdiff < len(input)
                        and input[tmpmathgetdiff][possibleSecondCharIndex] == "#"
                        and input[tmpmathgetdiff][currentCharIndex] == "#"
                    ):
                        print("ladies and gentlemen, we got him!")
                        totalTreePatternsIndex = +1

print("done")
print(totalTreePatternsIndex)
