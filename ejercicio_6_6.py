"""
Ejercicio 6.6. Catchs múltiples
Programa con interfaz gráfica que pide un valor numérico y calcula su
logaritmo neperiano y su raíz cuadrada. Cada método tiene varios bloques
except: uno para valores no positivos (excepción aritmética) y otro para
valores que no son numéricos.
"""

import math
import tkinter as tk


class CalculosNumericos:
    """Realiza dos cálculos matemáticos: el logaritmo neperiano de un valor y
    la raíz cuadrada de un valor."""

    @staticmethod
    def convertir(texto) -> float:
        """Convierte el texto ingresado en un número. Lanza ValueError si no
        es numérico (equivale a InputMismatchException en Java)."""
        numero = float(str(texto).strip().replace(",", "."))  # acepta 2,5 y 2.5
        if not math.isfinite(numero):
            raise ValueError("Valor no numérico")
        return numero

    @staticmethod
    def calcular_logaritmo_neperiano(valor) -> str:
        """Calcula el logaritmo neperiano del valor. Si el valor no es
        correcto se genera la excepción correspondiente."""
        try:
            numero = CalculosNumericos.convertir(valor)
            if numero <= 0:
                # Si el valor no es positivo, se genera una excepción aritmética
                raise ArithmeticError("El valor debe ser un número positivo")
            resultado = math.log(numero)
            return f"Resultado = {resultado}"
        except ArithmeticError:
            return "El valor debe ser un número positivo para calcular el logaritmo"
        except ValueError:
            return "El valor debe ser numérico para calcular el logaritmo"

    @staticmethod
    def calcular_raiz_cuadrada(valor) -> str:
        """Calcula la raíz cuadrada del valor. Si el valor no es correcto se
        genera la excepción correspondiente."""
        try:
            numero = CalculosNumericos.convertir(valor)
            if numero < 0:
                # Si el valor es negativo, se genera una excepción aritmética
                raise ArithmeticError("El valor debe ser un número positivo")
            resultado = math.sqrt(numero)
            return f"Resultado = {resultado}"
        except ArithmeticError:
            return "El valor debe ser un número positivo para calcular la raíz cuadrada"
        except ValueError:
            return "El valor debe ser numérico para calcular la raíz cuadrada"


class VentanaPrincipal(tk.Tk):
    """Ventana para ingresar un valor y calcular el logaritmo y la raíz."""

    def __init__(self):
        super().__init__()
        self.title("Cálculos numéricos")
        self.resizable(False, False)
        ancho, alto = 420, 270
        x = (self.winfo_screenwidth() - ancho) // 2
        y = (self.winfo_screenheight() - alto) // 2
        self.geometry(f"{ancho}x{alto}+{x}+{y}")
        self.inicio()

    def inicio(self):
        """Crea los componentes gráficos de la ventana."""
        self.valor = tk.Label(self, text="Valor numérico:", anchor="w")
        self.valor.place(x=20, y=20, width=105, height=23)
        self.campo_valor = tk.Entry(self)
        self.campo_valor.place(x=130, y=20, width=130, height=23)

        self.calcular = tk.Button(self, text="Calcular", command=self.calcular_valor)
        self.calcular.place(x=275, y=19, width=100, height=25)

        self.etiqueta_salida = tk.Label(self, text="Resultados:", anchor="w")
        self.etiqueta_salida.place(x=20, y=65, width=340, height=20)
        self.salida = tk.Text(self, state="disabled", font="TkFixedFont",
                              bg="white", relief="solid", borderwidth=1, wrap="word")
        self.salida.tag_config("error", foreground="#c00000")
        self.salida.tag_config("titulo", font=("TkFixedFont", 10, "bold"))
        self.salida.place(x=20, y=88, width=360, height=160)

    def calcular_valor(self):
        """Evento del botón Calcular: usa los dos métodos estáticos."""
        valor = self.campo_valor.get()
        resultados = [
            ("Logaritmo neperiano:", CalculosNumericos.calcular_logaritmo_neperiano(valor)),
            ("Raíz cuadrada:", CalculosNumericos.calcular_raiz_cuadrada(valor)),
        ]
        self.salida.config(state="normal")
        self.salida.delete("1.0", tk.END)
        for titulo, mensaje in resultados:
            self.salida.insert(tk.END, titulo + "\n", "titulo")
            etiqueta = "" if mensaje.startswith("Resultado") else "error"
            self.salida.insert(tk.END, mensaje + "\n\n", etiqueta)
        self.salida.config(state="disabled")


class Principal:
    """Punto de ingreso al programa de cálculos numéricos."""

    @staticmethod
    def main():
        mi_ventana_principal = VentanaPrincipal()  # Crea la ventana principal
        mi_ventana_principal.mainloop()            # Deja la ventana visible


if __name__ == "__main__":
    Principal.main()
