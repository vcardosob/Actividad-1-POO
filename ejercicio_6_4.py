"""
Ejercicio 6.4. Excepciones
Programa con interfaz gráfica que ejecuta la clase PruebaExcepciones: dos
bloques try/except/finally que lanzan excepciones. En lugar de imprimir en
consola, los mensajes se muestran en el área de texto de la ventana.
"""

import tkinter as tk


class PruebaExcepciones:
    """Lanza diferentes excepciones en situaciones específicas del programa.
    Los mensajes que se generan ayudan a identificar la porción de código que
    se ejecutó o no."""

    def __init__(self):
        self.mensajes = []  # Mensajes que el programa "imprime"

    def imprimir(self, mensaje: str):
        """Guarda un mensaje (equivale a System.out.println)."""
        self.mensajes.append(mensaje)

    def ejecutar(self) -> list:
        """Equivale al método main: tiene dos bloques try que generan
        excepciones que deben ser gestionadas."""
        self.mensajes = []

        # Primer bloque try
        try:
            self.imprimir("Ingresando al primer try")
            cociente = 10000 / 0  # Se lanza una excepción (división por cero)
            self.imprimir("Después de la división")  # Nunca se ejecuta
        except ZeroDivisionError:  # Se captura la excepción
            self.imprimir("División por cero")
        finally:
            # El bloque finally siempre se ejecuta, ocurra o no una excepción
            self.imprimir("Ingresando al primer finally")

        # Segundo bloque try
        try:
            self.imprimir("Ingresando al segundo try")
            objeto = None
            objeto.toString()  # Se lanza una excepción (objeto es None)
            # Esta instrucción nunca se ejecuta porque se lanzó una excepción
            self.imprimir("Imprimiendo objeto")
        except ZeroDivisionError:  # La excepción lanzada no es de este tipo
            self.imprimir("División por cero")
        except Exception:  # Se captura la excepción general
            self.imprimir("Ocurrió una excepción")
        finally:
            self.imprimir("Ingresando al segundo finally")

        return self.mensajes


class VentanaPrincipal(tk.Tk):
    """Ventana que ejecuta el programa y muestra los mensajes generados."""

    def __init__(self):
        super().__init__()
        self.title("Excepciones")
        self.resizable(False, False)
        ancho, alto = 380, 300
        x = (self.winfo_screenwidth() - ancho) // 2
        y = (self.winfo_screenheight() - alto) // 2
        self.geometry(f"{ancho}x{alto}+{x}+{y}")
        self.inicio()

    def inicio(self):
        """Crea los componentes gráficos de la ventana."""
        self.titulo = tk.Label(self, text="Programa PruebaExcepciones", anchor="w",
                               font=("TkDefaultFont", 10, "bold"))
        self.titulo.place(x=20, y=15, width=340, height=23)

        self.ejecutar = tk.Button(self, text="Ejecutar programa",
                                  command=self.ejecutar_programa)
        self.ejecutar.place(x=20, y=45, width=140, height=25)

        self.etiqueta_salida = tk.Label(self, text="Salida del programa:", anchor="w")
        self.etiqueta_salida.place(x=20, y=85, width=340, height=20)

        self.salida = tk.Text(self, state="disabled", font="TkFixedFont",
                              bg="white", relief="solid", borderwidth=1)
        self.salida.place(x=20, y=108, width=340, height=170)

    def ejecutar_programa(self):
        """Evento del botón Ejecutar: corre PruebaExcepciones y muestra la salida."""
        programa = PruebaExcepciones()
        mensajes = programa.ejecutar()
        self.salida.config(state="normal")
        self.salida.delete("1.0", tk.END)
        self.salida.insert(tk.END, "\n".join(mensajes))
        self.salida.config(state="disabled")


class Principal:
    """Punto de ingreso al programa de excepciones."""

    @staticmethod
    def main():
        mi_ventana_principal = VentanaPrincipal()  # Crea la ventana principal
        mi_ventana_principal.mainloop()            # Deja la ventana visible


if __name__ == "__main__":
    Principal.main()
