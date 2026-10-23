import tkinter as tk
from tkinter import messagebox
from notas import Notas


class VentanaPrincipal(tk.Tk):

    ANCHO = 280
    ALTO = 380

    def __init__(self):
        super().__init__()
        self.title("Notas")
        self.resizable(False, False)
        self.centrar()
        self.inicio()

    def centrar(self):
        x = (self.winfo_screenwidth() - self.ANCHO) // 2
        y = (self.winfo_screenheight() - self.ALTO) // 2
        self.geometry(f"{self.ANCHO}x{self.ALTO}+{x}+{y}")

    def inicio(self):
        self.campos = []
        for i in range(5):
            y = 20 + i * 30
            etiqueta = tk.Label(self, text=f"Nota {i + 1}:")
            etiqueta.place(x=20, y=y, width=60, height=23)
            campo = tk.Entry(self)
            campo.place(x=105, y=y, width=135, height=23)
            self.campos.append(campo)

        self.calcular_btn = tk.Button(self, text="Calcular", command=self.calcular)
        self.calcular_btn.place(x=20, y=170, width=100, height=23)

        self.limpiar_btn = tk.Button(self, text="Limpiar", command=self.limpiar)
        self.limpiar_btn.place(x=125, y=170, width=80, height=23)

        self.lbl_promedio = tk.Label(self, text="Promedio = ", anchor="w")
        self.lbl_promedio.place(x=20, y=210, width=240, height=23)

        self.lbl_desviacion = tk.Label(self, text="Desviación estándar = ", anchor="w")
        self.lbl_desviacion.place(x=20, y=240, width=240, height=23)

        self.lbl_mayor = tk.Label(self, text="Nota mayor = ", anchor="w")
        self.lbl_mayor.place(x=20, y=270, width=240, height=23)

        self.lbl_menor = tk.Label(self, text="Nota menor = ", anchor="w")
        self.lbl_menor.place(x=20, y=300, width=240, height=23)

    def calcular(self):
        notas = Notas()
        for i, campo in enumerate(self.campos):
            texto = campo.get().strip().replace(",", ".")
            if texto == "":
                messagebox.showwarning("Alerta", f"La nota {i + 1} no ha sido ingresada.")
                campo.focus()
                return
            try:
                notas.lista_notas[i] = float(texto)
            except ValueError:
                messagebox.showerror("Error", f"La nota {i + 1} no es un número válido.")
                campo.focus()
                return

        self.lbl_promedio.config(text=f"Promedio = {notas.calcular_promedio():.2f}")
        self.lbl_desviacion.config(text=f"Desviación estándar = {notas.calcular_desviacion():.2f}")
        self.lbl_mayor.config(text=f"Nota mayor = {notas.calcular_mayor()}")
        self.lbl_menor.config(text=f"Nota menor = {notas.calcular_menor()}")

    def limpiar(self):
        for campo in self.campos:
            campo.delete(0, tk.END)
