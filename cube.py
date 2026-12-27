import tkinter as tk

from mathutils import Projection


# probleme: si le cube se dessine lui meme, comment avoir les bonnes données: (dimensions, vecteurs, etc)
# pour correctement se dessiner?
# solution: le cube doit avoir une reference a la scene en propriete
# correction: ne marche pas avec notre architecture, cause un prob d'import circulaire
class Cube:

    def __init__(self, coors : tuple[int, int, int], pcouleur : str|None = None, ppixmap : str| None = None ):
        self.__coors = coors
        self.__couleur = pcouleur
        self.__pixmap = ppixmap
        # Le cube se dessine soit meme, il faut donc creer les faces du cube dn le constructeur
        # et aussi faire une fonction update qui reconstruit le cube

        # j'ai jamais compris l'interet de les garder.
        # self.__haut = phaut
        # self.__gauche = pgauche
        # self.__droite = pdroite

    # Tout les accesseurs


    @property
    def position(self)->tuple[int, int, int]:
        return self.__coors

    # @property
    # def get_haut(self):
    #     return self.__haut
    #
    # @property
    # def get_gauche(self):
    #     return self.__gauche
    #
    # @property
    # def get_droite(self):
    #     return self.__droite
    #
    @property
    def get_couleur(self):
        return self.__couleur
    
    @property
    def get_pixmap(self):
        return self.__pixmap

    
    
    # 3 segments verticaux, un sur sa position actuelle, un sur pos-i, dernier sur pos + j
    # (quand je dis vertical, je veux dire de notre point de vue, dans le repere c'est quand on avance sur les deux vecteurs simultanement)
    def draw(self, canvas: tk.Canvas, proj: Projection):
        x, y, depth = self.__coors
        # les indices peuvent tres bien etre utilisé comme des coefs de multiplications sur les vecteurs de toute facon. le cube a l'indice 0, 0, 0 a son coin sur l'origine par exemple
        # il suffit de rajouter un offset (sans quoi il dessinera le cube avec son coin inferieur droite sur le coin superieur gauche de son emplacement)
        # dessin aretes verticales
        aretes = [
                    # arete sur le coin inferieur droite (celle face a l'utilisateur)
                    (proj.grid_to_point(depth+x, depth+y), proj.grid_to_point(depth+x+1, depth+y+1)),

                    # arete droite
                    (proj.grid_to_point(depth+x-1, depth+y), proj.grid_to_point(depth+x, depth+y+1)),
                    # arete gauche
                    (proj.grid_to_point(depth+x, depth+y-1), proj.grid_to_point(depth+x+1, depth+y)),


                    # segments carré au dessus
                    # j'avoue ici j'ai pas trop reflechi et testé avec des combinaisons de -1 +1 un peu au hasard jusqu'a avoir le carré

                    (proj.grid_to_point(depth+x, depth+y), proj.grid_to_point(depth+x, depth+y-1)),
                    (proj.grid_to_point(depth+x, depth+y), proj.grid_to_point(depth+x-1, depth+y)),
                    (proj.grid_to_point(depth+x, depth+y-1), proj.grid_to_point(depth+x-1, depth+y-1)),
                    (proj.grid_to_point(depth+x-1, depth+y), proj.grid_to_point(depth+x-1, depth+y-1)),

                ]

        # puis dessiner un carré au dessus
        for (start, end) in aretes:
            _ = canvas.create_line(*start, *end)




        

    # # Tout les mutateurs
    # @set_case.setter
    # def set_case(self, ncase : Case):
    #     self.__case = ncase
    #
    # @set_couleur.setter
    # def set_couleur(self, ncouleur : str):
    #     pass
