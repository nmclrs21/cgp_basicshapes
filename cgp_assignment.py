import tkinter as tk

window = tk.Tk()
window.title("CGP Assignment")
window.geometry("500x500")

canvas = tk.Canvas(window, width=500, height=500, bg="white")
canvas.pack()

canvas.create_rectangle(50, 50, 200, 150, fill="blue")
canvas.create_oval(250, 50, 400, 150, fill="red")
canvas.create_line(50, 200, 400, 300, fill="black", width=3)

canvas.create_text(250, 450, text="Naomi Celeres", font=("Arial", 14))

window.mainloop()