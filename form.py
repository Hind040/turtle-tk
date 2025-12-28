import tkinter as tk
import turtle

class drawing:
    def __init__(self ,root ):
        self.root = root
        self.root.title('dwrawing app')

        self.canvas = tk.Canvas(root , width=500, height=500 )
        self.canvas.pack(side=tk.RIGHT)

        self.screen = turtle.TurtleScreen(self.canvas)
        self.turtle = turtle.RawTurtle(self.screen)
        self.turtle.speed(3)
        frame = tk.Frame(root)
        frame.pack(side=tk.LEFT , padx=10)

        tk.Button(frame, text="Triangle", command=self.draw_triangle).pack(fill="x")
        tk.Button(frame, text="Square", command=self.draw_square).pack(fill="x")
        tk.Button(frame, text="Circle", command=self.draw_circle).pack(fill="x")
        tk.Button(frame, text="Star", command=self.draw_star).pack(fill="x")
        tk.Button(frame, text="Clear", command=self.clear).pack(fill="x")

    def clear(self):
        self.turtle.clear()
        self.turtle.penup()
        self.turtle.home()
        self.turtle.pendown()
    
    def draw_triangle(self):
        self.clear()
        
        for _ in range(3):
            self.turtle.forward(100)
            self.turtle.left(120)

    def draw_square(self):
        self.clear()

        for _ in range(4):
            self.turtle.forward(100)
            self.turtle.left(90)

    
    def draw_circle(self):
        self.clear()

        self.turtle.circle(100)

    
    def draw_star(self):
        self.clear()

        for _ in range(5):
            self.turtle.forward(100)
            self.turtle.right(144)
    


    






    
