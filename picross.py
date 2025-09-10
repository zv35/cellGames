#!/usr/bin/env python
from gameEngine import gameObj
import os # For clearing screen
from time import sleep

class picross:
    def __init__(self, sizex, sizey):
        self.game = gameObj(sizex, sizey, selectionChoices=1)
        self.game.genRandom(fillChance=0.4)


    def returnHeader(self):
        # Return a list of numbers for the header
        # Maybe should return a string?
        headerX = [[] for i in range(self.game.sizey)]
        xGroup = 0
        headerY = [[] for i in range(self.game.sizex)]
        yGroup = 0

        for index, cell in enumerate(self.game.cellList):

            if not cell.solvedState:
                if not xGroup == 0:
                    headerX[cell.y].append(xGroup)
                    xGroup = 0
            else:
                xGroup += 1

            if index % self.game.sizex + 1 == self.game.sizex:
                if not xGroup == 0:
                    headerX[cell.y].append(xGroup)
                    xGroup = 0

        # Doing headerY in a different way, probably a better way to do this
        for col in range(self.game.sizex):
            yGroup = 0
            for row in range(self.game.sizey):
                cell = self.game.returnCell(col, row)

                if not cell.solvedState:
                    if not yGroup == 0:
                        headerY[cell.x].append(yGroup)
                        yGroup = 0
                else:
                    yGroup += 1

            if not yGroup == 0:
                headerY[cell.x].append(yGroup)

        return headerX, headerY



    def printGameBoard(self):
        headerX, headerY = self.returnHeader()
        self.game.renderRowes()

        # Convert list into string
        for index in range(len(headerX)):
            headerX[index] = " ".join(map(str, headerX[index]))
        longestHeaderX = len(max(headerX, key=len))

        # Convert Y header to string
        for index in range(len(headerY)):
            headerY[index] = "".join(map(str, headerY[index]))
        longestHeaderY = len(max(headerY, key=len))
        # Pad string with spaces
        for index, col in enumerate(headerY):
             headerY[index] = " " * (longestHeaderY - len(col)) + col


        # Print the Y header
        for row in range(longestHeaderY):
            print(" " * (longestHeaderX) + "    ", end="")
            for col in range(len(headerY)):
                print(headerY[col][row], "", end="")
            print("")

        # print the X header
        for index, row in enumerate(headerX):
            print(" " * (longestHeaderX - len(row)), row, end=" | ")

            row = self.game.rows[index]
            print(row, end="\033[0m\n")

        cursor = self.game.cursor
        print(f"\n({cursor.x},{cursor.y})")


        def manualCheck(self):
            pass
            # Function to manually check the game board. There are times when
            # the game is technically solved, but does not match the solvedState



if __name__ == "__main__":
    sizex = int(input("X Size: "))
    sizey = int(input("Y Size: "))

    os.system("clear")
    game = picross(sizex, sizey)
    game.printGameBoard()
    cursor = game.game.cursor

    char = None
    while not char == 'q':
        char = cursor.returnKey()
        if char == "[A":
            game.game.moveCursor(0, -1)
        elif char == "[B":
            game.game.moveCursor(0, 1)
        elif char == "[C":
            game.game.moveCursor(1, 0)
        elif char == "[D":
            game.game.moveCursor(-1, 0)
        elif char == " ":
            game.game.toggleCell(cursor.x, cursor.y)
        elif char == "m":
            cell = game.game.returnCell(cursor.x, cursor.y)
            if cell.marker == cell.defaultMarker:
                cell.marker = " X"
            else:
                cell.marker = cell.defaultMarker
        elif char == "/":
            cell = game.game.returnCell(cursor.x, cursor.y)
            if cell.marker == cell.defaultMarker:
                cell.marker = " ?"
            else:
                cell.marker = cell.defaultMarker

        if char == "s":
            if game.game.checkSoulution():
                for cell in game.game.cellList:
                    game.game.editCell(cell.x, cell.y, reset=True)
                os.system("clear")
                game.printGameBoard()
                print("You Won!")
                break
            else:
                print("Incorrect Solution!")
        else:
            game.game.returnCell(cursor.x, cursor.y).color = "6"
            os.system("clear")
            game.printGameBoard()
            game.game.returnCell(cursor.x, cursor.y).color = ""
            

