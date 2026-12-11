"""
Ejercicio 6.5. Lanzamiento de excepciones
Programa con interfaz gráfica que pide los datos de un vendedor (nombre,
apellidos y edad). La edad se verifica: si no es apropiada, el método lanza
una excepción ValueError (equivalente a IllegalArgumentException de Java) y
el mensaje se muestra en la ventana.
"""

import tkinter as tk


class Vendedor:
    """Modela un vendedor con nombre, apellidos y edad."""

    def __init__(self, nombre: str, apellidos: str):
        self._nombre = nombre        # Nombre del vendedor
        self._apellidos = apellidos  # Apellidos del vendedor
        self._edad = 0               # Edad del vendedor

    def imprimir(self) -> str:
        """Retorna los datos del vendedor para mostrarlos en pantalla."""
        return (f"Nombre del vendedor = {self._nombre}\n"
                f"Apellidos del vendedor = {self._apellidos}\n"
                f"Edad del vendedor = {self._edad}")

    def verificar_edad(self, edad: int):
        """Verifica que la edad sea apropiada; si no lo es, lanza la
        excepción correspondiente (throw new IllegalArgumentException)."""
        if edad < 0 or edad > 120:
            # La edad debe estar en el rango de 0 a 120
            raise ValueError("La edad no puede ser negativa ni mayor a 120.")
        if edad < 18:
            # El vendedor debe ser mayor de edad
            raise ValueError("El vendedor debe ser mayor de 18 años.")
        self._edad = edad  # La edad es correcta


class VentanaPrincipal(tk.Tk):
    """Ventana para ingresar los datos del vendedor."""

    def __init__(self):
        super().__init__()
        self.title("Vendedor")
        self.resizable(False, False)
        ancho, alto = 400, 330
        x = (self.winfo_screenwidth() - ancho) // 2
        y = (self.winfo_screenheight() - alto) // 2
        self.geometry(f"{ancho}x{alto}+{x}+{y}")
        self.inicio()

    def inicio(self):
        """Crea los componentes gráficos de la ventana."""
        self.nombre = tk.Label(self, text="Nombre del vendedor:", anchor="w")
        self.nombre.place(x=20, y=20, width=165, height=23)
        self.campo_nombre = tk.Entry(self)
        self.campo_nombre.place(x=190, y=20, width=185, height=23)

        self.apellidos = tk.Label(self, text="Apellidos del vendedor:", anchor="w")
        self.apellidos.place(x=20, y=50, width=165, height=23)
        self.campo_apellidos = tk.Entry(self)
        self.campo_apellidos.place(x=190, y=50, width=185, height=23)

        self.edad = tk.Label(self, text="Edad del vendedor:", anchor="w")
        self.edad.place(x=20, y=80, width=165, height=23)
        self.campo_edad = tk.Entry(self)
        self.campo_edad.place(x=190, y=80, width=185, height=23)

        self.crear = tk.Button(self, text="Crear vendedor", command=self.crear_vendedor)
        self.crear.place(x=190, y=115, width=185, height=25)

        self.etiqueta_salida = tk.Label(self, text="Resultado:", anchor="w")
        self.etiqueta_salida.place(x=20, y=155, width=340, height=20)
        self.salida = tk.Text(self, state="disabled", font="TkFixedFont",
                              bg="white", relief="solid", borderwidth=1, wrap="word")
        self.salida.tag_config("error", foreground="#c00000")
        self.salida.place(x=20, y=178, width=345, height=130)

    def mostrar(self, texto: str, error: bool = False):
        """Muestra un texto en el área de resultados (en rojo si es un error)."""
        self.salida.config(state="normal")
        self.salida.delete("1.0", tk.END)
        self.salida.insert(tk.END, texto, "error" if error else "")
        self.salida.config(state="disabled")

    def crear_vendedor(self):
        """Evento del botón Crear vendedor."""
        nombre = self.campo_nombre.get().strip()
        apellidos = self.campo_apellidos.get().strip()
        try:
            edad = int(self.campo_edad.get().strip())
        except ValueError:
            self.mostrar("Excepción: La edad debe ser un número entero.", True)
            return

        vendedor = Vendedor(nombre, apellidos)
        try:
            vendedor.verificar_edad(edad)  # Puede lanzar una excepción
        except ValueError as e:            # IllegalArgumentException
            self.mostrar(f"Excepción (ValueError): {e}", True)
            return
        self.mostrar(vendedor.imprimir())


class Principal:
    """Punto de ingreso al programa del vendedor."""

    @staticmethod
    def main():
        mi_ventana_principal = VentanaPrincipal()  # Crea la ventana principal
        mi_ventana_principal.mainloop()            # Deja la ventana visible


if __name__ == "__main__":
    Principal.main()
