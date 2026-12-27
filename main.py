import tkinter as tk
from scene import Scene
import os

# bootstrap en imperatif?

root = tk.Tk()
root.title("Isometric")

root.geometry("1280x720")
if os.getenv("ON_WAYLAND") :
    root.resizable(False, False)

try:
    root.attributes("-zoomed", True)
except:
    root.state("zoomed")
root.update()

root_width = root.winfo_width()
root_height = root.winfo_height()

frame_scene = tk.Frame(root, bg = "white", width = int(0.75*root_width), height = root_height)
frame_colpix = tk.Frame(root, bg = "black", width = int(0.25*root_width), height = root_height)
frame_scene.grid(column = 0, row = 0)
frame_colpix.grid(column = 1, row = 0)
frame_scene.grid_propagate(False)
frame_colpix.grid_propagate(False)
frame_scene.update()
frame_colpix.update()

frame_scene.columnconfigure(0, weight = 1)
frame_scene.rowconfigure(0, weight = 1)
canv = tk.Canvas(frame_scene, bg = "white")
canv.grid(column = 0, row = 0, sticky=tk.NSEW)
# taille canv pas encore calculé donc reporté (1, 1) par tk?
# correction: le resizing étant une idle task, peut etre forcé avec ca
# ref: https://stackoverflow.com/questions/34373533/winfo-width-returns-1-even-after-using-pack
canv.update_idletasks()

# -- scene init --
scene = Scene(
        canv,
        5,
        "null"
        )




root.mainloop()
