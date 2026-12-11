import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime


def leer_fecha(texto):
    """Convierte 'aaaa-mm-dd' a fecha. Lanza ValueError si el formato es inválido."""
    return datetime.strptime(texto.strip(), "%Y-%m-%d").date()


class Huesped:
    def __init__(self, nombres, apellidos, documento_identidad):
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento_identidad = documento_identidad
        self.fecha_ingreso = None
        self.fecha_salida = None

    def obtener_dias_alojamiento(self):
        return (self.fecha_salida - self.fecha_ingreso).days


class Habitacion:
    def __init__(self, numero, disponible, precio_dia):
        self.numero = numero
        self.disponible = disponible
        self.precio_dia = precio_dia
        self.huesped = None


class Hotel:
    """Hotel con diez habitaciones: 1-5 a $120.000 y 6-10 a $160.000 por día."""

    def __init__(self):
        self.habitaciones = [Habitacion(i, True, 120000 if i <= 5 else 160000)
                             for i in range(1, 11)]

    def buscar_habitacion(self, numero):
        for h in self.habitaciones:
            if h.numero == numero:
                return h
        return None

    def buscar_fecha_ingreso_habitacion(self, numero):
        h = self.buscar_habitacion(numero)
        if h and h.huesped:
            return h.huesped.fecha_ingreso.strftime("%Y-%m-%d")
        return ""

    def buscar_habitacion_ocupada(self, numero):
        h = self.buscar_habitacion(numero)
        return h is not None and not h.disponible


class VentanaHabitaciones(tk.Toplevel):
    """Muestra las diez habitaciones y su disponibilidad (layout grid)."""

    def __init__(self, padre, hotel):
        super().__init__(padre)
        self.hotel = hotel
        self.title("Habitaciones")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        cuadricula = ttk.Frame(self, padding=20)
        cuadricula.grid(row=0, column=0)
        for i, h in enumerate(self.hotel.habitaciones):
            fila, col = divmod(i, 5)
            celda = ttk.Frame(cuadricula, padding=(10, 10))
            celda.grid(row=fila, column=col)
            ttk.Label(celda, text=f"Habitación {h.numero}", font=("Arial", 10, "bold")).pack(anchor="w")
            color = "#007800" if h.disponible else "red"
            tk.Label(celda, text="Disponible" if h.disponible else "No disponible",
                     fg=color).pack(anchor="w")

        inferior = ttk.Frame(self, padding=(0, 0, 0, 15))
        inferior.grid(row=1, column=0)
        ttk.Label(inferior, text="Habitación a reservar:").pack(side="left", padx=10)
        self.spin = tk.Spinbox(inferior, from_=1, to=10, width=4, state="readonly")
        self.spin.pack(side="left", padx=10)
        ttk.Button(inferior, text="Aceptar", command=self.aceptar).pack(side="left", padx=10)

    def aceptar(self):
        numero = int(self.spin.get())
        if not self.hotel.buscar_habitacion_ocupada(numero):
            VentanaIngreso(self.master, self.hotel, numero)
            self.destroy()
        else:
            messagebox.showerror("Error", "La habitación está ocupada", parent=self)


class VentanaIngreso(tk.Toplevel):
    """Registro del ingreso de un huésped (layout grid)."""

    def __init__(self, padre, hotel, numero):
        super().__init__(padre)
        self.hotel = hotel
        self.numero = numero
        self.title("Ingreso")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        m = ttk.Frame(self, padding=15)
        m.grid()
        ttk.Label(m, text=f"Habitación: {self.numero}", font=("Arial", 10, "bold")).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=3)
        self.v_fecha = tk.StringVar()
        self.v_nombre = tk.StringVar()
        self.v_apellidos = tk.StringVar()
        self.v_doc = tk.StringVar()
        campos = [("Fecha (aaaa-mm-dd):", self.v_fecha), ("Nombre:", self.v_nombre),
                  ("Apellidos:", self.v_apellidos), ("Doc. Identidad:", self.v_doc)]
        fila = 1
        for texto, var in campos:
            if texto == "Nombre:":
                ttk.Label(m, text="Huésped", font=("Arial", 10, "bold")).grid(
                    row=fila, column=0, sticky="w", pady=3)
                fila += 1
            ttk.Label(m, text=texto).grid(row=fila, column=0, sticky="w", pady=3, padx=(0, 10))
            ttk.Entry(m, textvariable=var, width=18).grid(row=fila, column=1, pady=3)
            fila += 1
        ttk.Button(m, text="Aceptar", command=self.aceptar).grid(row=fila, column=0, pady=(10, 0), sticky="ew")
        ttk.Button(m, text="Cancelar", command=self.destroy).grid(row=fila, column=1, pady=(10, 0), sticky="ew")

    def aceptar(self):
        n, a, d = self.v_nombre.get().strip(), self.v_apellidos.get().strip(), self.v_doc.get().strip()
        if not (n and a and d and self.v_fecha.get().strip()):
            messagebox.showerror("Error", "Todos los campos son obligatorios", parent=self)
            return
        if not d.isdigit():
            messagebox.showerror("Error", "El documento de identidad debe ser numérico", parent=self)
            return
        try:
            fecha = leer_fecha(self.v_fecha.get())
        except ValueError:
            messagebox.showerror("Error", "La fecha no está en el formato solicitado (aaaa-mm-dd)", parent=self)
            return
        huesped = Huesped(n, a, d)
        huesped.fecha_ingreso = fecha
        hab = self.hotel.buscar_habitacion(self.numero)
        hab.huesped = huesped
        hab.disponible = False
        messagebox.showinfo("Mensaje", "El huésped ha sido registrado", parent=self)
        self.destroy()


class VentanaSalida(tk.Toplevel):
    """Registro de la salida de un huésped y cálculo del pago."""

    def __init__(self, padre, hotel, numero):
        super().__init__(padre)
        self.hotel = hotel
        self.numero = numero
        self.title("Salida huéspedes")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        m = ttk.Frame(self, padding=15)
        m.grid()
        ttk.Label(m, text=f"Habitación: {self.numero}", font=("Arial", 10, "bold")).grid(row=0, sticky="w", pady=3)
        ttk.Label(m, text="Fecha de ingreso: " +
                  self.hotel.buscar_fecha_ingreso_habitacion(self.numero)).grid(row=1, sticky="w", pady=3)
        ttk.Label(m, text="Fecha de salida (aaaa-mm-dd):").grid(row=2, sticky="w", pady=3)
        self.v_fecha = tk.StringVar()
        ttk.Entry(m, textvariable=self.v_fecha, width=28).grid(row=3, sticky="ew", pady=3)
        ttk.Button(m, text="Calcular", command=self.calcular).grid(row=4, sticky="ew", pady=3)
        self.lbl_dias = ttk.Label(m, text="Cantidad de días: ")
        self.lbl_dias.grid(row=5, sticky="w", pady=3)
        self.lbl_total = ttk.Label(m, text="Total: $")
        self.lbl_total.grid(row=6, sticky="w", pady=3)
        self.btn_registrar = ttk.Button(m, text="Registrar salida", command=self.registrar, state="disabled")
        self.btn_registrar.grid(row=7, sticky="ew", pady=3)

    def calcular(self):
        self.btn_registrar.config(state="disabled")
        hab = self.hotel.buscar_habitacion(self.numero)
        try:
            salida = leer_fecha(self.v_fecha.get())
        except ValueError:
            messagebox.showerror("Error", "La fecha no está en el formato solicitado (aaaa-mm-dd)", parent=self)
            return
        if salida > hab.huesped.fecha_ingreso:
            hab.huesped.fecha_salida = salida
            dias = hab.huesped.obtener_dias_alojamiento()
            total = dias * hab.precio_dia
            self.lbl_dias.config(text=f"Cantidad de días: {dias}")
            self.lbl_total.config(text=f"Total: ${total:,.0f}")
            self.btn_registrar.config(state="normal")
        else:
            messagebox.showerror("Error", "La fecha de salida debe ser mayor que la de ingreso", parent=self)

    def registrar(self):
        hab = self.hotel.buscar_habitacion(self.numero)
        hab.huesped = None
        hab.disponible = True
        messagebox.showinfo("Mensaje", "Se ha registrado la salida del huésped", parent=self)
        self.destroy()


class VentanaPrincipal(tk.Tk):
    def __init__(self, hotel):
        super().__init__()
        self.hotel = hotel
        self.title("Hotel")
        self.geometry("280x380")
        self.resizable(False, False)
        barra = tk.Menu(self)
        menu = tk.Menu(barra, tearoff=0)
        menu.add_command(label="Consultar habitaciones", command=self.consultar)
        menu.add_command(label="Salida de huéspedes", command=self.salida)
        barra.add_cascade(label="Menú", menu=menu)
        self.config(menu=barra)

    def consultar(self):
        VentanaHabitaciones(self, self.hotel)

    def salida(self):
        texto = simpledialog.askstring("Salida de huéspedes", "Ingrese número de habitación", parent=self)
        if texto is None:
            return  # Canceló
        try:
            numero = int(texto.strip())
        except ValueError:
            messagebox.showerror("Error", "Campo nulo o error en formato de número")
            return
        if numero < 1 or numero > 10:
            messagebox.showerror("Error", "El número de habitación debe estar entre 1 y 10")
        elif self.hotel.buscar_habitacion_ocupada(numero):
            VentanaSalida(self, self.hotel, numero)
        else:
            messagebox.showerror("Error", "La habitación ingresada no está ocupada")


if __name__ == "__main__":
    VentanaPrincipal(Hotel()).mainloop()
