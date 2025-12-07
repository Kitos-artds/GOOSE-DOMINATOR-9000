import tkinter as tk
from PIL import Image, ImageTk
import random
import threading
import time
import pygame
import ctypes
import os

# ====== ЗВУК ======
pygame.mixer.init()

def play_sound():
    pygame.mixer.music.load("stalinano.mp3")
    pygame.mixer.music.play(-1)

# ====== СТАВИМ ОБОИ ======
def set_wallpaper(path):
    abs_path = os.path.abspath(path)
    ctypes.windll.user32.SystemParametersInfoW(20, 0, abs_path, 3)

# ====== ПОГОНЯ ГУСЯ ======
def goose_chase(win, goose_size):
    speed = 15

    while True:
        # координаты мыши
        mx, my = win.winfo_pointerxy()

        # текущие координаты гуся
        gx = win.winfo_x()
        gy = win.winfo_y()

        # расчет
        if gx < mx:
            gx += speed
        else:
            gx -= speed

        if gy < my:
            gy += speed
        else:
            gy -= speed

        win.geometry(f"{goose_size}x{goose_size}+{gx}+{gy}")

        # столкновение
        if abs(mx - gx) < 40 and abs(my - gy) < 40:
            set_wallpaper("GUSYAMP.png")
            break

        time.sleep(0.02)

# ====== АКТИВАЦИЯ ======
def activate(main_win):
    threading.Thread(target=play_sound, daemon=True).start()

    goose_win = tk.Toplevel()
    goose_win.overrideredirect(True)
    goose_win.attributes("-topmost", True)

    goose_size = 150
    goose_win.geometry(f"{goose_size}x{goose_size}+100+100")

    # картинка маленького гоняющегося гуся
    chase_img = Image.open("GUSYAMP.png").resize((goose_size, goose_size))
    chase_tk = ImageTk.PhotoImage(chase_img)

    lbl = tk.Label(goose_win, image=chase_tk, bg="black")
    lbl.image = chase_tk
    lbl.pack()

    threading.Thread(target=goose_chase, args=(goose_win, goose_size), daemon=True).start()

# ====== ГЛАВНОЕ ОКНО ======
root = tk.Tk()
root.title("ГУСЯМП.EXE")
root.geometry("500x500")
root.config(bg="black")

img = Image.open("GUSYAMP.png").resize((350, 350))
tk_img = ImageTk.PhotoImage(img)

label = tk.Label(root, image=tk_img, bg="black")
label.pack(expand=True)

label.bind("<Button-1>", lambda e: activate(root))

root.mainloop()
