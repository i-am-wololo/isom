from scene import Scene
from cube import Cube
import tkinter as tk
import os


def settings(root: tk.Tk, dim: str):
    root.geometry(dim)
    if os.getenv("ON_WAYLAND") :
        root.resizable(False, False)

def scene_bootstrapper():
    root = tk.Tk()
    settings(root, "1280x720")
    canv = tk.Canvas(root)
    canv.pack(fill="both", expand=True)
    canv.update_idletasks()
    scene = Scene(canv, 5, "null")
    return root, scene


def test1():
    root, scene = scene_bootstrapper()
    scene.add_cube(Cube(
           (0, 0, 0)
        ))
    scene.add_cube(Cube(
           (0, 0, -1)
        ))
    root.mainloop()



if __name__ == "__main__":
    print("running test1...")
    test1()




