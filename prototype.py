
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
# ligne sur ivec*0
    for i in range(4):
# apres avoir compris le principe,
# simple op vectoriel où vecteur i est modulo pour les colonnes, vecteur j est // pour les lignes 
        canvas.create_line(origin[0], origin[1], origin[0]+3*ivec[0] + i*d, origin[1]+4*ivec[1])
        canvas.create_line(origin[0], origin[1], origin[0]+4*jvec[0], origin[1]+4*jvec[1])

        canvas.create_line(origin[0] + i * ivec[0], )



def resolve_coords(event):
    print(event.x, event.y)
    x, y = event.x - origin[0], event.y - origin[1]
    a, b = (x+2*y)//(4*d), (2*y-x)//(4*d)
    print("test bidon")
    print(a, b)
    


canvas.bind("<ButtonRelease-1>", resolve_coords)




draw_grid() 
root.mainloop()
