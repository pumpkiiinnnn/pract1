import tkinter as tk


root = tk.Tk()
canvas = tk.Canvas(root, width=500, height=400, bg="black")
canvas.pack()


canvas.create_arc(
    100, 100, 380, 380,
    start=30,
    extent=300,
    fill="yellow",
    outline="black"
)


r = 27
small_circle = canvas.create_oval(
    290 - r,
    150 - r,
    290 + r,
    150 + r,
    fill="black"
)


root.mainloop()

canvas.pack()

root.mainloop()