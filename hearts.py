import tkinter as tk
import math

class Rotating3DHeart:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=800, height=800, bg='black')
        self.canvas.pack()
        self.A = 0
        self.B = 0
        self.animate()

    def animate(self):
        self.canvas.delete("all")
        width, height = 800, 800
        zbuffer = [[0 for _ in range(width)] for _ in range(height)]

        for t in range(0, 628, 5):
            for p in range(0, 628, 3):
                theta = t / 100
                phi = p / 100

                x = 16 * math.sin(theta) ** 3
                y = 13 * math.cos(theta) - 5 * math.cos(2 * theta) - 2 * math.cos(3 * theta) - math.cos(4 * theta)
                r = 1

                sinA, cosA = math.sin(self.A), math.cos(self.A)
                sinB, cosB = math.sin(self.B), math.cos(self.B)

                x_rot = cosB * x + sinA * sinB * y
                y_rot = cosA * y - sinA * x
                z = 10 + r * math.cos(phi)  # Reduce z offset to zoom in
                ooz = 1 / z

                scale_x = 100
                scale_y = 100
                xp = int(width/2 + scale_x * ooz * x_rot)
                yp = int(height/2 - scale_y * ooz * y_rot)

                if 0 <= xp < width and 0 <= yp < height:
                    if ooz > zbuffer[yp][xp]:
                        zbuffer[yp][xp] = ooz
                        char = '0' if (xp + yp) % 2 == 0 else '1'
                        self.canvas.create_text(xp, yp, text=char, fill='red', font=('Courier', 8))

        self.A += 0.03
        self.B += 0.02
        self.root.after(50, self.animate)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Zoomed 3D Rotating Heart - 0s and 1s")
    app = Rotating3DHeart(root)
    root.mainloop()
