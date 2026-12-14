import pygame
import numpy as np
import random
import time
COLOR_BG = (10, 10, 10)
COLOR_GRID = (40, 40, 40)
COLOR_1 = (0, 0, 0)  # noir 1
COLOR_0 = (255, 255, 255)  # blanc 0
COLOR_2 = (255, 0, 0)  # rouge 2
COLOR_3 = (0, 0, 255)  # blue
COLOR_4 = (0, 225, 0)  # vert



def Moore_for_cell(cells, row,col):  # cette fonction rend Retourne les 8 voisins de Moore d'une cellule avec des conditions périodiques aux frontières.
    rowN = (row - 1) % cells.shape[0]
    rowS = (row + 1) % cells.shape[0]
    colW = (col - 1) % cells.shape[1]
    colE = (col + 1) % cells.shape[1]
    North = cells[rowN, col]
    South = cells[rowS, col]
    East = cells[row, colE]
    West = cells[row, colW]
    NorthEast= cells[rowN, colE]
    SouthWest = cells[rowS, colW]
    NorthWest = cells[rowN, colW]
    SouthEast= cells[rowS, colE]
    return [North, South, East, West, NorthEast, SouthEast, NorthWest, SouthWest]

def shift(cells, row, col, Pz, Pe):
    List=Moore_for_cell(cells, row,col)
    sum0=0
    sum1=0
    for i in range(len(List)):
        sum0+=List[i]//2
    for i in range(len(List)):
        sum1+=List[i]%2

    if cells[row,col]==0:
        if sum0 < Pz and sum1 <Pe :
            cells[row,col]=0
        elif sum0 < Pz and sum1 >= Pe :
            cells[row,col]= 1
        elif sum0 >= Pz and sum1 <Pe :
            cells[row,col]=2
        else:
            cells[row,col]=3

    elif cells[row,col]==1 :
        if sum0 <Pz:
            cells[row,col]=1
        else:
            cells[row,col]=3

    elif cells[row,col]==2 :
        if sum1 <Pe:
            cells[row,col]=1
        else:
            cells[row,col]=3
    else:
        cells[row,col]=3
    return cells

def update(screen, cells, size, Pz,Pe, with_progress=False):
    updated_cells = np.zeros((cells.shape[0], cells.shape[1]))
    for row, col in np.ndindex(cells.shape):

        if cells[row, col] == 0:
            color = COLOR_0
        elif cells[row, col] == 1:
            color = COLOR_1
        elif cells[row, col] == 2:
            color = COLOR_2
        elif cells[row, col] == 3:
            color = COLOR_3
        else:
            color = COLOR_4

        if row <= cells.shape[0] - 1 and col <= cells.shape[1] -1:
            updated_cells=shift(cells, row, col, Pz,Pe)
        pygame.draw.rect(screen, color, (col * size, row * size, size - 1, size - 1))
    return updated_cells

def main(Pz,Pe):
    pygame.init()
    screen = pygame.display.set_mode((800, 800))
    cells = np.random.choice(
        [0, 1, 2, 3],
        size=(80, 80),
        p=[0.4, 0.3, 0.2, 0.1]
    )
    screen.fill(COLOR_GRID)
    update(screen, cells, 10,Pz,Pe)
    pygame.display.flip()
    pygame.display.update()
    running = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    #running = not running
                    update(screen, cells,10,Pz,Pe)
                    pygame.display.update()
            if pygame.mouse.get_pressed()[0]:
                pos = pygame.mouse.get_pos()
                cells[pos[1] // 10, pos[0] // 10] = 2
                update(screen, cells, 10,Pz,Pe)
                pygame.display.update()
        screen.fill(COLOR_GRID)

        if running:
            cells = update(screen, cells, 10, Pz,Pe, with_progress=True)
            pygame.display.update()

        time.sleep(0.000000001)

    if __name__ == '__main__':
        main()


main(6,7)

