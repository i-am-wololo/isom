import tkinter as tk


# probleme: si le cube se dessine lui meme, comment avoir les bonnes données: (dimensions, vecteurs, etc)
# pour correctement se dessiner?
# solution: le cube doit avoir une reference a la scene en propriete
class Cube:

    def __init__(self, pcanv : tk.Canvas, pcase : list, pcouleur : str = None, ppixmap : str = None):
        self.__canv = pcanv
        self.__case = pcase
        self.__couleur = pcouleur
        self.__pixmap = ppixmap
        # Le cube se dessine soit meme, il faut donc creer les faces du cube dn le constructeur
        # et aussi faire une fonction update qui reconstruit le cube
        self.__haut = phaut
        self.__gauche = pgauche
        self.__droite = pdroite

    # Tout les accesseurs

    @property
    def get_canv(self):
        return self.__case

    @property
    def get_case(self):
        return self.__case

    @property
    def get_haut(self):
        return self.__haut

    @property
    def get_gauche(self):
        return self.__gauche

    @property
    def get_droite(self):
        return self.__droite

    @property
    def get_couleur(self):
        return self.__couleur
    
    @property
    def get_pixmap(self):
        return self.__pixmap

    # # Tout les mutateurs
    # @set_case.setter
    # def set_case(self, ncase : Case):
    #     self.__case = ncase
    #
    # @set_couleur.setter
    # def set_couleur(self, ncouleur : str):
    #     pass
