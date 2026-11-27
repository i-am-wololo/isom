import tkinter as tk

class Cube:

    def __init__(self, pcanv : tk.Canvas, pcase : Case, phaut : int, pgauche : int, pdroite : int, pcouleur : str = None, ppixmap : str = None):
        self.__canv = pcanv
        self.__case = pcase
        self.__haut = phaut
        self.__gauche = pgauche
        self.__droite = pdroite
        self.__couleur = pcouleur
        self.__pixmap = ppixmap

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

    # Tout les mutateurs
    @set_case.setter
    def set_case(self, ncase : Case):
        self.__case = ncase

    @set_couleur.setter
    def set_couleur(self, ncouleur : str):
        pass