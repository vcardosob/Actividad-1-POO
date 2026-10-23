import tkinter as tk
from ventanas_figuras import (VentanaCilindro, VentanaEsfera, VentanaPiramide,
                              VentanaCubo, VentanaPrisma)

class VentanaPrincipal(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Figuras")
        self.resizable(False, False)
        ancho, alto = 480, 120
        x = (self.winfo_screenwidth() - ancho) // 2
        y = (self.winfo_screenheight() - alto) // 2
        self.geometry(f"{ancho}x{alto}+{x}+{y}")
        self.inicio()

    def inicio(self):
        botones = [("Cilindro", VentanaCilindro), ("Esfera", VentanaEsfera),
                   ("Pirámide", VentanaPiramide), ("Cubo", VentanaCubo),
                   ("Prisma", VentanaPrisma)]
        for i, (texto, clase) in enumerate(botones):
            tk.Button(self, text=texto, width=9,
                      command=lambda c=clase: self.abrir(c)).grid(row=0, column=i, padx=8, pady=40)

    def abrir(self, clase_ventana):
        """Evento: abre la ventana de la figura seleccionada."""
        clase_ventana(self)
