from dataclasses import dataclass

# classe pour faciliter les calculs, s'occupe de faire la proj 
# feature sympa pour le debuggage, dataclass automatically implements les methodes _repr_

# pour plus tard: si avancer dans les deux vecteurs nous permet d'avoir la diagonale
# alors on peut aussi calculer la profondeur de cette facon
# utile pour trier les cubes plus tard

@dataclass
class Projection:
    scalefactor: int
    origin: tuple[int, int]

    # vecteurs
    # i = (2d, d), j = (-2d, d)
    @property
    def i(self)->tuple[int, int]:
        return (2*self.scalefactor, self.scalefactor)

    @property
    def j(self)->tuple[int, int]:
        return (-2*self.scalefactor, self.scalefactor)
    
    
    # \forall a, b in notre environment (flemme d'ecrire des vrai maths tex)
    # P(x, y) = (a*i_1+b*j_1, a*i_2+b*j_2) 
    def grid_to_point(self, x: int, y: int):
        return (self.origin[0]+x*self.i[0]+y*self.j[0],
                self.origin[1]+x*self.i[1]+y*self.j[1]
               )

    # reciproque P_{a, b} =
    def point_to_grid(self, x: int, y: int)->tuple[int, int]:
        return (x+2*y)//(4*self.scalefactor), (2*y-x)//(4*self.scalefactor)



