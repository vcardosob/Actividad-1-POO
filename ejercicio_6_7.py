"""
Ejercicio 6.7. Validación de campos
Programa con interfaz gráfica para crear un equipo de maratón de programación
y añadirle programadores (máximo tres). Los nombres y apellidos se validan:
no pueden tener dígitos ni más de 20 caracteres. Si el equipo está completo o
un campo no es válido, se genera una excepción y se muestra su mensaje.
"""

import tkinter as tk


class Programador:
    """Modela un integrante de un equipo de maratón de programación."""

    def __init__(self, nombre: str, apellidos: str):
        self._nombre = nombre        # Nombre del programador
        self._apellidos = apellidos  # Apellidos del programador

    def get_nombre(self) -> str:
        return self._nombre

    def get_apellidos(self) -> str:
        return self._apellidos


class EquipoMaratonProgramacion:
    """Modela un equipo de programadores que participará en una maratón de
    programación."""

    def __init__(self, nombre_equipo: str, universidad: str, lenguaje_programacion: str):
        self._nombre_equipo = nombre_equipo
        self._universidad = universidad
        self._lenguaje_programacion = lenguaje_programacion
        self._tamano_equipo = 0                # Inicialmente el equipo está vacío
        self._programadores = [None] * 3       # Arreglo de tres programadores

    def get_nombre_equipo(self) -> str:
        return self._nombre_equipo

    def get_tamano_equipo(self) -> int:
        return self._tamano_equipo

    def get_programadores(self) -> list:
        return self._programadores[:self._tamano_equipo]

    def esta_lleno(self) -> bool:
        """Determina si el arreglo de programadores está lleno."""
        return self._tamano_equipo == len(self._programadores)

    def anadir(self, programador: Programador):
        """Añade un programador al equipo. Lanza una excepción si el equipo
        está completo."""
        if self.esta_lleno():
            raise Exception("El equipo está completo. No se pudo agregar programador.")
        self._programadores[self._tamano_equipo] = programador
        self._tamano_equipo += 1

    @staticmethod
    def validar_campo(campo: str):
        """Valida que el campo no tenga dígitos y que su longitud no sea
        superior a 20 caracteres. Si no cumple, genera la excepción."""
        for c in campo:
            if c.isdigit():
                raise Exception("El nombre no puede tener dígitos.")
        if len(campo) > 20:
            raise Exception("La longitud no debe ser superior a 20 caracteres.")


class VentanaPrincipal(tk.Tk):
    """Ventana para crear el equipo y añadir sus integrantes."""

    def __init__(self):
        super().__init__()
        self.title("Maratón de programación")
        self.resizable(False, False)
        ancho, alto = 440, 480
        x = (self.winfo_screenwidth() - ancho) // 2
        y = (self.winfo_screenheight() - alto) // 2
        self.geometry(f"{ancho}x{alto}+{x}+{y}")
        self.equipo = None  # Todavía no se ha creado el equipo
        self.inicio()

    def fila(self, texto: str, y: int) -> tk.Entry:
        """Crea una etiqueta con su campo de texto en la posición y."""
        etiqueta = tk.Label(self, text=texto, anchor="w")
        etiqueta.place(x=20, y=y, width=195, height=23)
        campo = tk.Entry(self)
        campo.place(x=220, y=y, width=185, height=23)
        return campo

    def inicio(self):
        """Crea los componentes gráficos de la ventana."""
        negrita = ("TkDefaultFont", 10, "bold")
        tk.Label(self, text="Datos del equipo", anchor="w", font=negrita).place(
            x=20, y=12, width=300, height=23)
        self.campo_equipo = self.fila("Nombre del equipo:", 40)
        self.campo_universidad = self.fila("Universidad:", 70)
        self.campo_lenguaje = self.fila("Lenguaje de programación:", 100)
        self.crear_equipo_boton = tk.Button(self, text="Crear equipo",
                                            command=self.crear_equipo)
        self.crear_equipo_boton.place(x=220, y=132, width=185, height=25)

        tk.Label(self, text="Datos del integrante", anchor="w", font=negrita).place(
            x=20, y=175, width=300, height=23)
        self.campo_nombre = self.fila("Nombre del integrante:", 203)
        self.campo_apellidos = self.fila("Apellidos del integrante:", 233)
        self.anadir_boton = tk.Button(self, text="Añadir integrante",
                                      command=self.anadir_integrante)
        self.anadir_boton.place(x=220, y=265, width=185, height=25)

        self.etiqueta_integrantes = tk.Label(self, text="Integrantes del equipo (0/3):",
                                             anchor="w", font=negrita)
        self.etiqueta_integrantes.place(x=20, y=310, width=380, height=23)
        self.lista = tk.Listbox(self, relief="solid", borderwidth=1)
        self.lista.place(x=20, y=336, width=385, height=66)

        self.mensaje = tk.Label(self, text="", anchor="nw", justify="left",
                                wraplength=385)
        self.mensaje.place(x=20, y=412, width=385, height=50)

    def mostrar(self, texto: str, error: bool = False):
        """Muestra un mensaje (en rojo si es un error, en verde si no)."""
        self.mensaje.config(text=texto, fg="#c00000" if error else "#1b7a1b")

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        for p in self.equipo.get_programadores():
            self.lista.insert(tk.END, f"{p.get_nombre()} {p.get_apellidos()}")
        self.etiqueta_integrantes.config(
            text=f"Integrantes del equipo ({self.equipo.get_tamano_equipo()}/3):")

    def crear_equipo(self):
        """Evento del botón Crear equipo."""
        self.equipo = EquipoMaratonProgramacion(
            self.campo_equipo.get().strip(),
            self.campo_universidad.get().strip(),
            self.campo_lenguaje.get().strip())
        self.actualizar_lista()
        self.mostrar(f"Equipo '{self.equipo.get_nombre_equipo()}' creado correctamente.")

    def anadir_integrante(self):
        """Evento del botón Añadir integrante: valida y añade el programador."""
        if self.equipo is None:
            self.mostrar("Primero debe crear el equipo.", True)
            return
        nombre = self.campo_nombre.get().strip()
        apellidos = self.campo_apellidos.get().strip()
        try:
            EquipoMaratonProgramacion.validar_campo(nombre)     # Valida el nombre
            EquipoMaratonProgramacion.validar_campo(apellidos)  # Valida los apellidos
            self.equipo.anadir(Programador(nombre, apellidos))  # Puede fallar
        except Exception as e:
            self.mostrar(f"Excepción: {e}", True)
            return
        self.actualizar_lista()
        self.campo_nombre.delete(0, tk.END)
        self.campo_apellidos.delete(0, tk.END)
        self.mostrar("Integrante añadido correctamente.")


class Principal:
    """Punto de ingreso al programa de la maratón de programación."""

    @staticmethod
    def main():
        mi_ventana_principal = VentanaPrincipal()  # Crea la ventana principal
        mi_ventana_principal.mainloop()            # Deja la ventana visible


if __name__ == "__main__":
    Principal.main()
