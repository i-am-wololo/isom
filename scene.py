import tkinter as tk
import json
# import cube as c
from mathutils import Projection
from cube import Cube

# partout où je regarde, les getters et setters ne sont pas prefixé de get ni de set
# de plus, les enlever fait plus propre car on a l'impression de simplement manipuler des variables


class Scene:
    
    # proj peut etre passé manuellement pour debug, mais en general faudrait que la scene l'initialise elle meme avec ses calculs
    def __init__(self, pcanv : tk.Canvas, pgrid_size : int, porientation : str, proj: Projection|None = None):


        self.__canv: tk.Canvas = pcanv
        self.__grid_size: int = pgrid_size
        self.__scale_factor: int = 32 
        self.__cube: list[list[list[Cube|None]]] = [[[None for _ in range(pgrid_size)] for _ in range(pgrid_size)] for _ in range(pgrid_size//2)]
        self.__l_cubes: list[Cube] = []
        self.__orientation: str = porientation
        if proj == None:
            # si cell_size est la taille d'un segment d'une cellule ()
            # alors safe de le mettre en scale factor
            canvas_center: tuple[int, int] = self.__canv.winfo_width(), self.__canv.winfo_height()
            print(canvas_center)
            self.__proj = Projection(
                    self.__scale_factor,
                    origin=(canvas_center[0] // 2, canvas_center[1] // 2)
                )
        # fini d'initialiser, on dessine notre trame
        print("fin init")
        self.update()
    
    @property
    def canv(self) -> tk.Canvas:
        return self.__canv

    @property
    def grid_size(self) -> int:
        return self.__grid_size

    @property
    def cell_size(self) -> int:
        return self.__cell_size

    @property
    def get_cube(self) -> list[list[list[Cube|None]]]:
        return self.__cube

    @property
    def get_l_cubes(self) -> list[Cube]:
        return self.__l_cubes

    @property
    def get_orientation(self) -> str:
        return self.__orientation

    @property
    def projection(self)->Projection:
        return self.__proj

    # initialise un cube a la position ncube? mais dans ce cas, ncube est un triplet pour les coors?
    # enlevé car impossible a faire avec un simple setter
    # @set_cube.setter
    # def set_cube(self, ncube: tuple[int, int, int]):
    #     # self.__cube = ncube
    #     self.__cube[ncube[0]][ncube[1]][ncube[2]] = Cube()
    
    # rotation clockwise
    def rotation(self) -> None:
        """ x les étages du cube (matrices), y les listes, et z chaque élément """
        for x in self.__cube:
            for y in x:
                y.reverse()
            x.reverse()

    def antirotation(self) -> None:
        pass
   
    def draw_grid(self)->None:
        # determine la postion des lignes constituant la scene sur un repère orthonormé
        # puis convertis ces positions en un repère dimétrique et dessine la base.
        # la grille est de taille fixée 1024 pixels par 1024 pixels, chaque cellule est de talle 
        # 1024 // nombre de cellules (grid_size), la grid est constituée de lignes.
        for i in range(4):
            starth, endh = self.__proj.grid_to_point(0, i), self.__proj.grid_to_point(4, i)
            startv, endv = self.__proj.grid_to_point(i, 0), self.__proj.grid_to_point(i, 4)
            print(starth, endh, startv, endv)
            _ = self.__canv.create_line(*starth, *endh)
            _ = self.__canv.create_line(*startv, *endv)

        print("fin_dessin")
    

    # inspiré vaguement de ca: https://en.wikipedia.org/wiki/Scene_graph
    def update(self):
        # reactulise la canvas
        # cette fonction est trigger par un event:
        # a la pose d'un cube ou autre evenement, update est appelé et regarde la matrice, 
        # puis reconstruis toute la scene, sur le canvas en lui même, aucun objet n'est réelement déplacé. 
        # étapes:
        # dessine grille (avec helper draw_grid)
        # regarde self.l__cubes
        # pour chaque cube, appelle 
        # probleme pour le futur, self.l__cubes a l'ordre des cubes inseré,
        # pas l'ordre des cubes du plus proche de l'origine au plus loin
        # pour que l'illusion fasse effet, faut dessiner les cubes arrières avant
        
        # le tri des cubes par profondeurs devrait il se faire ici? ou a l'insertion?
        # a l'insertion serait plus judicieux j'ai l'impression

        self.draw_grid()
        for i in self.__l_cubes:
            i.draw(self.__canv, self.__proj)
        

    def add_cube(self, cube : Cube):

        """ Ajoute un objet cube de classe Cube à la position indiquée dans le Big cube
            puis apelle update() pour rafraichir la scene """
        x, y, z = cube.position
        self.__cube[x][y][z] = cube
        self.__l_cubes.append(cube)

        self.update()

    def del_cube(self, cube : Cube, position : tuple[int, int, int]):

        """ Remplace un objet cube de classe Cube à la position indiquée dans le Big cube
            par None puis apelle update() pour rafraichir la scene """

        x, y, z = position
        self.__cube[x][y][z] = None
        for i in range(len(self.__l_cubes)):
            if self.__l_cubes[i] == cube:
                _ = self.__l_cubes.pop(i) 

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


# small utility functions

# relation de preordre (n'est pas vraiment d'ordre total car des elements ont des symmetriques, même plusieurs)
# (1,0,1), (0,1,1), (2,0,0) sont symetriques entre eux
def cube_depth_key(cube: Cube):
    x, y, z = cube.position
    return x+y+z





