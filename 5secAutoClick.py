import tkinter as tk
import pyautogui
import threading
import time
import keyboard

def mudar_cor_temporariamente():
    root.config(bg="green")
    frame.config(bg="green")
    title.config(bg="green")
    f9_label.config(bg="green")
    f8_label.config(bg="green")
    root.update()
    time.sleep(5)
    root.config(bg=cor_original)
    frame.config(bg=cor_original)
    title.config(bg=cor_original)
    f9_label.config(bg=cor_original)
    f8_label.config(bg=cor_original)
    root.update()

def hold_mouse():
    threading.Thread(target=mudar_cor_temporariamente).start()
    pyautogui.mouseDown()
    time.sleep(5)
    pyautogui.mouseUp()

def click_repeatedly():
    def clicar():
        end_time = time.time() + 5
        while time.time() < end_time:
            pyautogui.click()
            time.sleep(0.05)
    threading.Thread(target=mudar_cor_temporariamente).start()
    threading.Thread(target=clicar).start()

def start_listener():
    keyboard.add_hotkey('F9', lambda: threading.Thread(target=hold_mouse).start())
    keyboard.add_hotkey('F8', lambda: threading.Thread(target=click_repeatedly).start())


# Interface
root = tk.Tk()
root.title("5 SEC AUTO CLICKER INSANO- By @saaclevi")
root.geometry("500x160")
root.resizable(False, False)
cor_original = root.cget("bg")

frame = tk.Frame(root, padx=20, pady=20, bg=cor_original)
frame.pack(anchor="w")

title = tk.Label(frame, text="Atalhos do Mouse", font=("Comic Sans MS", 14, "bold"),
                 anchor="w", justify="left", bg=cor_original)
title.pack(fill="x", pady=(0, 10))

f9_label = tk.Label(frame, text="F9 → Segura o botão esquerdo por 5 segundos",
                    font=("Comic Sans MS", 11), anchor="w", justify="left", bg=cor_original)
f9_label.pack(fill="x", pady=2)

f8_label = tk.Label(frame, text="F8 → Clique rápido por 5 segundos",
                    font=("Comic Sans MS", 11), anchor="w", justify="left", bg=cor_original)
f8_label.pack(fill="x", pady=2)

start_listener()
root.mainloop()
