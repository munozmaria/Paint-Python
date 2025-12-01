from tkinter import *
from tkinter import colorchooser
import os
from pathlib import Path
import platform


window = Tk()
window.title("Tableau")


canvas = Canvas(window, width=800, height=600, bg="black")
canvas.pack()

is_drawing = False
last_x, last_y = 0, 0
lines = []
current_color = "white"
current_width = 3


def start_drawing(event):
    global is_drawing, last_x, last_y
    is_drawing = True
    last_x, last_y = event.x, event.y

def stop_drawing(event):
    global is_drawing
    is_drawing = False

def draw(event):
    global last_x, last_y
    if is_drawing:
        line = canvas.create_line(
            last_x, last_y, event.x, event.y,
            fill=current_color, width=current_width
        )
        lines.append(line)
        last_x, last_y = event.x, event.y

def undo(event=None):
    if lines:
        canvas.delete(lines.pop())

def clear_canvas():
    canvas.delete("all")
    lines.clear()

def choose_color():
    global current_color
    color = colorchooser.askcolor()[1]
    if color:
        current_color = color

def change_width(val):
    global current_width
    current_width = int(val)


def save_image():
    downloads = Path.home() / "Downloads"
    ps_path = downloads / "Image.ps"

    canvas.postscript(file=str(ps_path), colormode="color")
    
    system = platform.system()
    if system == "Darwin": 
        os.system(f"open {downloads}")
    elif system == "Windows":
        os.startfile(downloads)
    else:
        os.system(f"xdg-open {downloads}")

    print("Fichier sauvegardé dans :", ps_path)


toolbar = Frame(window, bg="gray20")
toolbar.pack(fill="x")

Button(toolbar,  text="Tout effacer", command=clear_canvas).pack(side="left", padx=5, pady=5)
Button(toolbar, text="Couleur", command=choose_color).pack(side="left", padx=5)
Button(toolbar, text="Sauvegarder", command=save_image).pack(side="left", padx=5)

Scale(toolbar, from_=1, to=20, orient=HORIZONTAL, label="Épaisseur", command=change_width)\
    .pack(side="left", padx=5)


canvas.bind("<Button-1>", start_drawing)
canvas.bind("<ButtonRelease-1>", stop_drawing)
canvas.bind("<B1-Motion>", draw)
window.bind("<Control-z>", undo)

window.mainloop()
