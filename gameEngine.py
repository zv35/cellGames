#!/usr/bin/env python3
# Main game engine file to build other cell based games
from random import random
import getch

class gameObj:
    # Make cell list immutable?
    cellList = []
    rows = None


    def __init__(self, sizex, sizey, selectionChoices=1, enableCursor=True):
        self.sizex = sizex
        self.sizey = sizey
        self.selectionChoices = selectionChoices
        if enableCursor:
            self.cursor = self.cursor()


    def genRandom(self, fillChance=0.5):
        for col in range(self.sizey):
            for row in range(self.sizex):
                # Determine if cell will be filled
                # TODO use int random
                cellFilled = random() > fillChance
                # Create cell and assign random value
                self.cellList.append(self.Cell(row, col, cellFilled))


    def renderRowes(self):
        # Split the cell array into rows
        # TODO make this part more readable
        rows = [self.cellList[i * self.sizex:(i + 1) * self.sizex] for i in
            range((len(self.cellList) + self.sizex - 1) // self.sizex )]

        # Combine rows into one string
        for row in range(len(rows)):
            rows[row] = "".join(map(str, rows[row]))

        self.rows = rows
        #self.renderedString = " \033[0m\n".join(rows) + " \033[0m"


    def returnCell(self, x, y):
        # Convert x,y to index
        cellIndex = y * self.sizex + x
        return self.cellList[cellIndex]


    def editCell(self, x, y, selection=None, marker=None, reset=False):
        # Function to edit the various values of each cell to an arbitrary value
        cell = self.returnCell(x, y)
        if not selection == None:
            # If selection is None, then dont change the
            cell.selected = selection

        if not marker == None:
            cell.marker = marker

        if reset:
            cell.marker = cell.defaultMarker
            cell.color  = ""


    def toggleCell(self, x, y):
        # Function shorthand for flipping a 1 bit cell
        cell = self.returnCell(x, y)
        if self.selectionChoices:
            cell.selected = not cell.selected
        else:
            raise Eception("Only 1-bit selections can be toggled!")


    def checkSoulution(self):
        # Go through all cells and make sure they are the correct state.
        # Might cause an issue where some boards are correct but don't match the
        # "correct" state.
        for cell in self.cellList:
            if cell.selected != cell.solvedState:
                return False
        return True

    def moveCursor(self, x, y):
        x += self.cursor.x
        y += self.cursor.y
        if self.sizex > x and x >= 0:
            self.cursor.x = x
        if self.sizey > y and y >= 0:
            self.cursor.y = y


    class cursor:
        x = 0
        y = 0

        def returnKey(self):
            key = getch.getch()
            if key == '\x1b':
                # [A = up
                # [B = down'
                # [C = right
                # [D = left
                return getch.getch() + getch.getch()
            else:
                return key


    class Cell:
        def __init__(self, x, y, solvedState, defaultMarker="██"):
            self.x = x
            self.y = y
            self.selected = 0 # A zero is used instead of a bool for more advanced
                              # games that have more than 1 bit of selection
            self.solvedState = solvedState # The correct state of the cell
                                           # True for filled in
            self.marker = defaultMarker # What string to use when printing this
                                        # cell
            self.defaultMarker = defaultMarker # What marker to revert to
            self.color = "" # Additional color codes to apply


        def __str__(self):
            if self.selected:
                coloredMarker = f"\033[{self.color};90;40m{self.marker}"
            elif not self.selected:
                coloredMarker = f"\033[{self.color};97;40m{self.marker}"
            else:
                # For multi bit selections use selection as color code
                coloredMarker = f"\033[{self.selected};40m{self.marker}"
            return coloredMarker

#        def __bool__(self):
#            return self.selected


#if __name__ == "__main__":
#    # For testing
#    game = gameObj(5,5)
#    game.genRandom()


