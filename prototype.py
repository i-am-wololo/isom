import os
import tkinter as tk


root = tk.Tk()
root.geometry("1280x720")
canvas = tk.Canvas(root, bg = "white")
canvas.pack(fill = "both", expand=True )
# formule i = (d, 2d) j = (-2d, d)

if os.getenv("ON_WAYLAND") :
    root.resizable(False, False)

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

# avec pour offset l'origine
def formuleP_ab(x, y):
    return origin[0]+x*ivec[0]+y*jvec[0], origin[1]+x*ivec[1]+y*jvec[1]




def draw_grid():
# ligne sur ivec*0
# apres avoir compris le principe,
# simple op vectoriel où vecteur i est modulo pour les colonnes, vecteur j est // pour les lignes 
    for i in range(4):
        start, end = formuleP_ab(0, i), formuleP_ab(4, i)
        canvas.create_line(start[0], start[1], end[0], end[1])

        # canvas.create_line(origin[0] + i * ivec[0])



def resolve_coords(event):
    print(event.x, event.y)
    x, y = event.x - origin[0], event.y - origin[1]
    a, b = (x+2*y)//(4*d), (2*y-x)//(4*d)
    print("test bidon")
    print(a, b)
    


canvas.bind("<ButtonRelease-1>", resolve_coords)




draw_grid() 
root.mainloop()
