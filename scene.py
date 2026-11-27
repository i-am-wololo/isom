import tkinter as tk
import cube.py as cu

class Scene:
    
    def __init__(pcanv : tk.Tk, pgrid_size : int, porientation : str):

        self.__canv = pcanv
        self.__grid_size = psize
        self.__cell_size = 1024 // self.__grid_size
        self.__cube = [[[None for i in range(grid_size)] for j in range(grid_size)] for k in range(grid_size//2)]
        self.__orientation = porientation
    
    @property
    def get_canv(self) -> tk.Tk:
        return self.__canv

    @property
    def get_grid_size(self) -> int:
        return self.__grid_size

    @property
    def get_cell_size(self) -> int:
        return self.__cell_size

    @property
    def get_cube(self) -> list:
        return self.__cube

    @property
    def get_orientation(self) -> str:
        return self.__orientation

    @set_cube.setter
    def set_cube(self, ncube):
        self.__cube = ncube

    @rotation.setter
    def rotation(self) -> None:
        """ x les étages du cube (matrices), y les listes, et z chaque élément """
        for x in self.__cube:
            for y in x:
                y.reverse()
            x.reverse()
        return None
   
    def draw_grid(self):
        #determine la postion des lignes constituant la scene sur un repère orthonormé
        #puis convertis ces positions en un repère dimétrique et dessine la base.
        #la grille est de taille fixée 1024 pixels par 1024 pixels, chaque cellule est de talle 
        #1024 // nombre de cellules (grid_size), la grid est constituée de lignes.
        pass

    def update(self):
        # reactulise la canvas
        # cette fonction est trigger par un event:
        # a la pose d'un cube ou autre evenement, update est appelé et regarde la matrice, 
        # puis reconstruis toute la scene, sur le canvas en lui même, aucun objet n'est réelement déplacé. 
        # étapes:
        # dessine grille (avec helper draw_grid)
        # regarde self.__cube
        # pour chaque cube, appelle 
        pass

    def add_cube(self, cube : cu.Cube, position : tuple):

        """ Ajoute un objet cube de classe Cube à la position indiquée dans le Big cube
            puis apelle update() pour rafraichir la scene """

        self.__cube[position[0], position[1], position[2]] = cube
        update()

    def del_cube(self, position : tuple):

        """ Remplace un objet cube de classe Cube à la position indiquée dans le Big cube
            par None puis apelle update() pour rafraichir la scene """

        self.__cube[position[0], position[1], position[2]] = None
        update()
        pass

    def exporter(self):
        #sauvegarde l'objet de classe Scene dans un fichier txt, les éléments seront stockés en brut
        #chaque attribut est mis sur un ligne
        pass

    def importer(self, path : str):
        #charge un objet de classe Scene à partir d'un fichier txt
        #chaque ligne lue comporte un attribut
        pass
