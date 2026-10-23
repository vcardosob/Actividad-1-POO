import tkinter as tk
from tkinter import messagebox
from figuras import Cilindro, Esfera, Piramide, Cubo, Prisma

def dibujar_cilindro(c):
    c.create_oval(60, 15, 140, 35, outline="blue", width=2)
    c.create_line(60, 25, 60, 100, fill="blue", width=2)
    c.create_line(140, 25, 140, 100, fill="blue", width=2)
    c.create_arc(60, 90, 140, 110, start=180, extent=180,
                 style="arc", outline="blue", width=2)

def dibujar_esfera(c):
    c.create_oval(50, 10, 150, 110, outline="blue", width=2)
    c.create_oval(50, 50, 150, 70, outline="blue", dash=(3, 3))

def dibujar_piramide(c):
    c.create_line(30, 100, 120, 100, fill="blue", width=2)
    c.create_line(120, 100, 170, 75, fill="blue", width=2)
    c.create_line(30, 100, 95, 15, fill="blue", width=2)
    c.create_line(120, 100, 95, 15, fill="blue", width=2)
    c.create_line(170, 75, 95, 15, fill="blue", width=2)
    c.create_line(30, 100, 80, 75, fill="blue", dash=(3, 3))
    c.create_line(80, 75, 170, 75, fill="blue", dash=(3, 3))
    c.create_line(80, 75, 95, 15, fill="blue", dash=(3, 3))

def dibujar_cubo(c):
    c.create_rectangle(40, 40, 110, 110, outline="blue", width=2)
    c.create_rectangle(70, 15, 140, 85, outline="blue", width=2)
    for (x1, y1, x2, y2) in [(40, 40, 70, 15), (110, 40, 140, 15),
                             (40, 110, 70, 85), (110, 110, 140, 85)]:
        c.create_line(x1, y1, x2, y2, fill="blue", width=2)

def dibujar_prisma(c):
    c.create_rectangle(30, 50, 120, 110, outline="blue", width=2)
    c.create_rectangle(65, 20, 155, 80, outline="blue", width=2)
    for (x1, y1, x2, y2) in [(30, 50, 65, 20), (120, 50, 155, 20),
                             (30, 110, 65, 80), (120, 110, 155, 80)]:
        c.create_line(x1, y1, x2, y2, fill="blue", width=2)

class VentanaFigura(tk.Toplevel):

    def __init__(self, padre, titulo, campos, dibujo):
        super().__init__(padre)
        self.title(titulo)
        self.resizable(False, False)
        self.entradas = []

        canvas = tk.Canvas(self, width=200, height=125, bg="white",
                           highlightthickness=1, highlightbackground="gray")
        canvas.grid(row=0, column=0, columnspan=2, padx=15, pady=10)
        dibujo(canvas)

        fila = 1
        for etiqueta in campos:
            tk.Label(self, text=etiqueta).grid(row=fila, column=0, sticky="e", padx=10, pady=3)
            entrada = tk.Entry(self, width=15)
            entrada.grid(row=fila, column=1, padx=10, pady=3)
            self.entradas.append(entrada)
            fila += 1

        tk.Button(self, text="Calcular", width=15, command=self.calcular).grid(
            row=fila, column=0, columnspan=2, pady=8)
        self.lbl_volumen = tk.Label(self, text="Volumen (cm³):")
        self.lbl_volumen.grid(row=fila + 1, column=0, columnspan=2, sticky="w", padx=15)
        self.lbl_superficie = tk.Label(self, text="Superficie (cm²):")
        self.lbl_superficie.grid(row=fila + 2, column=0, columnspan=2, sticky="w", padx=15, pady=(0, 10))

    def crear_figura(self, valores):
        raise NotImplementedError("Cada ventana debe crear su figura")

    def calcular(self):
        try:
            valores = []
            for entrada in self.entradas:
                numero = float(entrada.get().replace(",", "."))
                if numero <= 0:
                    raise ValueError
                valores.append(numero)
            figura = self.crear_figura(valores)
            self.lbl_volumen.config(text=f"Volumen (cm³): {figura.get_volumen():.2f}")
            self.lbl_superficie.config(text=f"Superficie (cm²): {figura.get_superficie():.2f}")
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de número", parent=self)

class VentanaCilindro(VentanaFigura):
    def __init__(self, padre):
        super().__init__(padre, "Cilindro", ["Radio (cm):", "Altura (cm):"], dibujar_cilindro)

    def crear_figura(self, v):
        return Cilindro(v[0], v[1])

class VentanaEsfera(VentanaFigura):
    def __init__(self, padre):
        super().__init__(padre, "Esfera", ["Radio (cm):"], dibujar_esfera)

    def crear_figura(self, v):
        return Esfera(v[0])

class VentanaPiramide(VentanaFigura):
    def __init__(self, padre):
        super().__init__(padre, "Pirámide", ["Base (cm):", "Altura (cm):", "Apotema (cm):"], dibujar_piramide)

    def crear_figura(self, v):
        return Piramide(v[0], v[1], v[2])

class VentanaCubo(VentanaFigura):
    def __init__(self, padre):
        super().__init__(padre, "Cubo", ["Lado (cm):"], dibujar_cubo)

    def crear_figura(self, v):
        return Cubo(v[0])

class VentanaPrisma(VentanaFigura):
    def __init__(self, padre):
        super().__init__(padre, "Prisma", ["Largo (cm):", "Ancho (cm):", "Altura (cm):"], dibujar_prisma)

    def crear_figura(self, v):
        return Prisma(v[0], v[1], v[2])
