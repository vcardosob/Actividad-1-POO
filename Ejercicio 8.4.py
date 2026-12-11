# Ejercicio 8.4 - Nómina (Interfaz gráfica con tkinter)
# Abrir en IDLE y ejecutar con F5.
import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from enum import Enum


class TipoCargo(Enum):
    DIRECTIVO = "Directivo"
    ESTRATEGICO = "Estratégico"
    OPERATIVO = "Operativo"


class TipoGenero(Enum):
    MASCULINO = "Masculino"
    FEMENINO = "Femenino"


class Empleado:
    """Modela un empleado de una empresa."""

    def __init__(self, nombre, apellidos, cargo, genero, salario_dia,
                 dias_trabajados, otros_ingresos, pagos_salud, aporte_pensiones):
        self.nombre = nombre
        self.apellidos = apellidos
        self.cargo = cargo
        self.genero = genero
        self.salario_dia = salario_dia
        self.dias_trabajados = dias_trabajados
        self.otros_ingresos = otros_ingresos
        self.pagos_salud = pagos_salud
        self.aporte_pensiones = aporte_pensiones

    def calcular_nomina(self):
        """(días * sueldo por día) + otros ingresos - pagos salud - aporte pensiones"""
        return (self.salario_dia * self.dias_trabajados + self.otros_ingresos
                - self.pagos_salud - self.aporte_pensiones)


class ListaEmpleados:
    """Contenedor de empleados y total de la nómina."""

    def __init__(self):
        self.lista = []
        self.total_nomina = 0.0

    def agregar_empleado(self, empleado):
        self.lista.append(empleado)

    def calcular_total_nomina(self):
        self.total_nomina = sum(e.calcular_nomina() for e in self.lista)
        return self.total_nomina

    def obtener_matriz(self):
        return [(e.nombre, e.apellidos, f"{e.calcular_nomina():.2f}") for e in self.lista]

    def convertir_texto(self):
        texto = ""
        for e in self.lista:
            texto += (f"Nombre = {e.nombre}\n"
                      f"Apellidos = {e.apellidos}\n"
                      f"Cargo = {e.cargo.name}\n"
                      f"Género = {e.genero.name}\n"
                      f"Salario por día = ${e.salario_dia}\n"
                      f"Días trabajados = {e.dias_trabajados}\n"
                      f"Otros ingresos = ${e.otros_ingresos}\n"
                      f"Pagos salud = ${e.pagos_salud}\n"
                      f"Aportes pensiones = ${e.aporte_pensiones}\n"
                      f"Sueldo mensual = ${e.calcular_nomina():.2f}\n"
                      "---------\n")
        texto += f"Total nómina = ${self.calcular_total_nomina():.2f}"
        return texto


class VentanaAgregarEmpleado(tk.Toplevel):
    """Ventana para ingresar los datos de un empleado."""

    def __init__(self, padre, lista):
        super().__init__(padre)
        self.lista = lista
        self.title("Agregar Empleado")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        marco = ttk.Frame(self, padding=15)
        marco.grid()
        etiquetas = ["Nombre:", "Apellidos:", "Cargo:", "Género:", "Salario por día:",
                     "Días trabajados al mes:", "Otros ingresos:", "Pagos por salud:",
                     "Aportes pensiones:"]
        filas = {"nombre": 0, "apellidos": 1, "cargo": 2, "genero": 3, "salario": 4,
                 "dias": 5, "otros": 6, "salud": 7, "pensiones": 8}
        for i, texto in enumerate(etiquetas):
            ttk.Label(marco, text=texto).grid(row=i, column=0, sticky="w", pady=4, padx=(0, 15))

        self.v_nombre = tk.StringVar()
        self.v_apellidos = tk.StringVar()
        self.v_salario = tk.StringVar()
        self.v_otros = tk.StringVar()
        self.v_salud = tk.StringVar()
        self.v_pensiones = tk.StringVar()
        self.v_genero = tk.StringVar(value="MASCULINO")

        ttk.Entry(marco, textvariable=self.v_nombre, width=18).grid(row=filas["nombre"], column=1)
        ttk.Entry(marco, textvariable=self.v_apellidos, width=18).grid(row=filas["apellidos"], column=1)

        self.combo_cargo = ttk.Combobox(marco, values=[c.value for c in TipoCargo],
                                        state="readonly", width=16)
        self.combo_cargo.current(0)
        self.combo_cargo.grid(row=filas["cargo"], column=1)

        marco_gen = ttk.Frame(marco)
        marco_gen.grid(row=filas["genero"], column=1, sticky="w")
        ttk.Radiobutton(marco_gen, text="Masculino", variable=self.v_genero,
                        value="MASCULINO").pack(anchor="w")
        ttk.Radiobutton(marco_gen, text="Femenino", variable=self.v_genero,
                        value="FEMENINO").pack(anchor="w")

        ttk.Entry(marco, textvariable=self.v_salario, width=18).grid(row=filas["salario"], column=1)
        self.spin_dias = tk.Spinbox(marco, from_=1, to=31, width=5, state="readonly")
        self.spin_dias.grid(row=filas["dias"], column=1, sticky="w")
        self.poner_dias(30)
        ttk.Entry(marco, textvariable=self.v_otros, width=18).grid(row=filas["otros"], column=1)
        ttk.Entry(marco, textvariable=self.v_salud, width=18).grid(row=filas["salud"], column=1)
        ttk.Entry(marco, textvariable=self.v_pensiones, width=18).grid(row=filas["pensiones"], column=1)

        botones = ttk.Frame(marco)
        botones.grid(row=9, column=0, columnspan=2, pady=(12, 0))
        ttk.Button(botones, text="Agregar", command=self.anadir_empleado).pack(side="left", padx=10)
        ttk.Button(botones, text="Borrar", command=self.confirmar_borrar).pack(side="left", padx=10)

    def poner_dias(self, valor):
        self.spin_dias.config(state="normal")
        self.spin_dias.delete(0, "end")
        self.spin_dias.insert(0, str(valor))
        self.spin_dias.config(state="readonly")

    def limpiar_campos(self):
        for v in (self.v_nombre, self.v_apellidos, self.v_salario,
                  self.v_otros, self.v_salud, self.v_pensiones):
            v.set("")
        self.poner_dias(30)
        self.combo_cargo.current(0)
        self.v_genero.set("MASCULINO")

    def confirmar_borrar(self):
        if messagebox.askyesno("Confirmar", "¿Desea borrar los datos ingresados?", parent=self):
            self.limpiar_campos()

    def anadir_empleado(self):
        nombre = self.v_nombre.get().strip()
        apellidos = self.v_apellidos.get().strip()
        if not nombre or not apellidos:
            messagebox.showerror("Error", "El nombre y los apellidos son obligatorios", parent=self)
            return
        try:
            salario = float(self.v_salario.get().strip())
            dias = int(self.spin_dias.get())
            otros = float(self.v_otros.get().strip())
            salud = float(self.v_salud.get().strip())
            pensiones = float(self.v_pensiones.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Campo vacío o error en formato de número", parent=self)
            return
        if min(salario, otros, salud, pensiones) < 0:
            messagebox.showerror("Error", "Los valores no pueden ser negativos", parent=self)
            return
        cargo = TipoCargo(self.combo_cargo.get())
        genero = TipoGenero[self.v_genero.get()]
        self.lista.agregar_empleado(Empleado(nombre, apellidos, cargo, genero,
                                             salario, dias, otros, salud, pensiones))
        messagebox.showinfo("Mensaje", "El empleado ha sido agregado", parent=self)
        self.limpiar_campos()


class VentanaNomina(tk.Toplevel):
    """Muestra la nómina en una tabla y el total de la empresa."""

    def __init__(self, padre, lista):
        super().__init__(padre)
        self.lista = lista
        self.title("Nómina de Empleados")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        marco = ttk.Frame(self, padding=15)
        marco.grid()
        ttk.Label(marco, text="Lista de empleados:").grid(row=0, column=0, sticky="w")
        tabla = ttk.Treeview(marco, columns=("nombre", "apellidos", "sueldo"),
                             show="headings", height=6)
        for col, texto, ancho in (("nombre", "NOMBRE", 110), ("apellidos", "APELLIDOS", 110),
                                  ("sueldo", "SUELDO", 110)):
            tabla.heading(col, text=texto)
            tabla.column(col, width=ancho, anchor="center")
        for fila in self.lista.obtener_matriz():
            tabla.insert("", "end", values=fila)
        tabla.grid(row=1, column=0, pady=8)
        total = self.lista.calcular_total_nomina()
        ttk.Label(marco, text=f"Total nómina mensual = $ {total:.2f}").grid(row=2, column=0, sticky="w")


class VentanaPrincipal(tk.Tk):
    """Ventana principal con la barra de menús."""

    def __init__(self):
        super().__init__()
        self.empleados = ListaEmpleados()
        self.title("Nómina")
        self.geometry("280x380")
        self.resizable(False, False)
        self.inicio()
        self.protocol("WM_DELETE_WINDOW", self.salir)

    def inicio(self):
        barra = tk.Menu(self)
        menu = tk.Menu(barra, tearoff=0)
        menu.add_command(label="Agregar empleado", command=self.agregar_empleado)
        menu.add_command(label="Calcular nómina", command=self.calcular_nomina)
        menu.add_separator()
        menu.add_command(label="Guardar archivo", command=self.guardar_archivo)
        barra.add_cascade(label="Menú", menu=menu)
        self.config(menu=barra)

    def salir(self):
        if messagebox.askyesno("Salir", "¿Desea salir de la aplicación?"):
            self.destroy()

    def agregar_empleado(self):
        VentanaAgregarEmpleado(self, self.empleados)

    def hay_empleados(self):
        if not self.empleados.lista:
            messagebox.showwarning("Advertencia", "Aún no hay empleados registrados")
            return False
        return True

    def calcular_nomina(self):
        if self.hay_empleados():
            VentanaNomina(self, self.empleados)

    def guardar_archivo(self):
        if not self.hay_empleados():
            return
        carpeta = filedialog.askdirectory(title="Seleccione la carpeta")
        if carpeta:
            ruta = os.path.join(carpeta, "Nómina.txt")
            try:
                with open(ruta, "w", encoding="utf-8") as archivo:
                    archivo.write(self.empleados.convertir_texto())
                messagebox.showinfo("Mensaje", f"El archivo Nómina.txt se ha creado en {carpeta}")
            except OSError as e:
                messagebox.showerror("Error", f"No se pudo crear el archivo: {e}")


if __name__ == "__main__":
    VentanaPrincipal().mainloop()
