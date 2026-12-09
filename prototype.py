
import tkinter as tk


root = tk.Tk()
root.geometry("1280x720")
canvas = tk.Canvas(root, bg = "white")
canvas.pack(fill = "both", expand=True )
# formule i = (d, 2d) j = (-2d, d)

# avec un d 
origin = 1280//2, 720//2 # hardcodé car on ne peut pas avoir la screenwidth de root?
print(origin)

d = 32  # facteur d'echelle
ivec, jvec =  (d*2, d), (-2*d, d) # vecteurs du repère isomètrique 


def point(x, y):
    """ afficher les points """
    print("coors", x, y)
    c = d//10
    canvas.create_rectangle(x-c, y-c, x+c, y+c)




def draw_grid():
    for i in range(16):
        # apres avoir compris le principe,
        # simple op vectoriel où vecteur i est modulo pour les colonnes, vecteur j est // pour les lignes 
        point(origin[0]+((i%4)*ivec[0])+((i//4)*jvec[0]), origin[1]+((i%4)*ivec[1])+((i//4)*jvec[1]))



draw_grid() 
root.mainloop()
