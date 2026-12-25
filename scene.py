import tkinter as tk
import json
# import cube as c
from mathutils import Projection


class Scene:
    
    # proj passé manuellement pour debug, mais en general faudrait que la scene l'initialise elle meme avec ses calculs
    def __init__(self, pcanv : tk.Tk, pgrid_size : int, porientation : str, proj: Projection|None):


        self.__canv = pcanv
        self.__grid_size = pgrid_size
        self.__cell_size = 1024 // self.__grid_size
        self.__cube = [[[None for i in range(pgrid_size)] for j in range(pgrid_size)] for k in range(pgrid_size//2)]
        self.__l_cubes = []
        self.__orientation = porientation
        if proj == None:
            # si cell_size est la taille d'un segment d'une cellule ()
            # alors safe de le mettre en scale factor
            canvas_center: tuple[int, int] = self.__canv.winfo_width(), self.__canv.winfo_height()
            self.__proj = Projection(
                    self.__cell_size,
                    origin=(canvas_center[0] // 2, canvas_center[1] // 2)
                )
    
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
    def get_l_cubes(self) -> list:
        return self.__l_cubes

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
        # regarde self.l__cubes
        # pour chaque cube, appelle 
        pass

    def add_cube(self, cube : c.Cube, position : list):

        """ Ajoute un objet cube de classe Cube à la position indiquée dans le Big cube
            puis apelle update() pour rafraichir la scene """

        self.__cube[position[0], position[1], position[2]] = cube
        self.__l_cubes += cube

        self.update()

    def del_cube(self, cube : c.Cube, position : list):

        """ Remplace un objet cube de classe Cube à la position indiquée dans le Big cube
            par None puis apelle update() pour rafraichir la scene """

        self.__cube[position[0], position[1], position[2]] = None
        for i in range(len(self.__l_cubes)):
            if self.__l_cubes[i] == cube:
                self.__l_cubes.pop(i)

        self.update()

    def exporter(self, name : str):

        """ Prends en parametre le nom du fichier voulu, en json, et le remplis
        des infos du cube sous la forme "([[cube.case, cube.couleur, cube.pixmap], [same... times n]], 
        {'gridsize' : Scene.grid_size, 'cell_size' = Scene.cell_size}, 'orientation' = Scene.orientation})" """

        json_str = ""

        cube_list = []
        for k in self.__l_cubes:
            l += [[k.__case, k.__couleur, k.__pixmap]]

        scene_att = dict()
        scene_att['grid_size'] = self.__grid_size
        scene_att['cell_size'] = self.__cell_size
        scene_att['orientation'] = self.__orientation

        with open(name, 'w') as file:
            file.write(json.dumps((scene_att, cube_list)))

    def importer(self, name : str):

        """ Prends en parametre le nom du fichier de sauvegarde json, il faut
        donc que ce fichier soit dans le meme dossier que ce programme. lit le fichier, 
        donne ses attributs a la scene, puis fait les cubes et les 
        ajoute au BIG CUBE de la sene """

        json_str = ""

        with open(name, 'r') as file:
            json_str = file.readall()
        save = json.loads(json_str)
        scene_att = save[0]
        cube_list = save[1]

        self.__grid_size = scene_att['grid_size']
        self.__cell_size = scene_att['cell_size']
        self.__orientation = scene_att['orientation']

        for k in cube_list:
            new_cube = c.Cube(self.__canv, k[0], k[1], k[2])
            self.add_cube(new_cube, k[0])

