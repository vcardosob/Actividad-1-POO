import os
import tkinter as tk
from tkinter import ttk, messagebox


class Contacto:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

    def a_linea(self):
        return f"{self.nombre}!{self.telefono}\n"


class GestorContactos:
    def __init__(self, archivo):
        self.archivo = archivo
        if not os.path.exists(archivo):
            open(archivo, "w", encoding="utf-8").close()

    def leer(self):
        contactos = []
        with open(self.archivo, "r", encoding="utf-8") as f:
            for linea in f:
                if "!" in linea:
                    nombre, telefono = linea.strip().split("!", 1)
                    contactos.append(Contacto(nombre, telefono))
        return contactos

    def guardar(self, contactos):
        with open(self.archivo, "w", encoding="utf-8") as f:
            for c in contactos:
                f.write(c.a_linea())

    def crear(self, nuevo):
        contactos = self.leer()
        for c in contactos:
            if c.nombre.lower() == nuevo.nombre.lower():
                return False
        contactos.append(nuevo)
        self.guardar(contactos)
        return True

    def actualizar(self, nombre, telefono):
        contactos = self.leer()
        for c in contactos:
            if c.nombre.lower() == nombre.lower():
                c.telefono = telefono
                self.guardar(contactos)
                return True
        return False

    def eliminar(self, nombre):
        contactos = self.leer()
        restantes = [c for c in contactos
                     if c.nombre.lower() != nombre.lower()]
        if len(restantes) == len(contactos):
            return False
        self.guardar(restantes)
        return True

class Aplicacion:
    def __init__(self, ventana):
        carpeta = os.path.dirname(os.path.abspath(__file__))
        self.gestor = GestorContactos(
            os.path.join(carpeta, "friendsContact.txt"))

        ventana.title("CRUD de contactos")

        tk.Label(ventana, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        self.txt_nombre = tk.Entry(ventana, width=30)
        self.txt_nombre.grid(row=0, column=1, columnspan=3, pady=5)

        tk.Label(ventana, text="Teléfono:").grid(row=1, column=0, padx=5, pady=5)
        self.txt_telefono = tk.Entry(ventana, width=30)
        self.txt_telefono.grid(row=1, column=1, columnspan=3, pady=5)

        botones = [("Create", self.crear), ("Read", self.leer),
                   ("Update", self.actualizar), ("Delete", self.eliminar)]
        for i, (texto, accion) in enumerate(botones):
            tk.Button(ventana, text=texto, width=10,
                      command=accion).grid(row=2, column=i, padx=5, pady=10)

        self.tabla = ttk.Treeview(ventana, columns=("nombre", "telefono"),
                                  show="headings")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("telefono", text="Teléfono")
        self.tabla.grid(row=3, column=0, columnspan=4, padx=10, pady=10)
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)

    def validar(self):
        nombre = self.txt_nombre.get().strip()
        telefono = self.txt_telefono.get().strip()
        if not nombre or "!" in nombre or not telefono.isdigit():
            messagebox.showwarning(
                "Datos inválidos",
                "Escribe un nombre (sin !) y un teléfono solo con números.")
            return None
        return Contacto(nombre, telefono)

    def crear(self):
        contacto = self.validar()
        if contacto:
            if self.gestor.crear(contacto):
                self.leer()
                messagebox.showinfo("Listo", "Contacto creado.")
            else:
                messagebox.showerror("Error", "Ese nombre ya existe.")

    def leer(self):
        self.tabla.delete(*self.tabla.get_children())
        for c in self.gestor.leer():
            self.tabla.insert("", "end", values=(c.nombre, c.telefono))

    def actualizar(self):
        contacto = self.validar()
        if contacto:
            if self.gestor.actualizar(contacto.nombre, contacto.telefono):
                self.leer()
                messagebox.showinfo("Listo", "Teléfono actualizado.")
            else:
                messagebox.showerror("Error", "No existe ese contacto.")

    def eliminar(self):
        nombre = self.txt_nombre.get().strip()
        if self.gestor.eliminar(nombre):
            self.leer()
            messagebox.showinfo("Listo", "Contacto eliminado.")
        else:
            messagebox.showerror("Error", "No existe ese contacto.")

    def seleccionar(self, evento):
        seleccion = self.tabla.selection()
        if seleccion:
            fila = self.tabla.set(seleccion[0])
            self.txt_nombre.delete(0, "end")
            self.txt_nombre.insert(0, fila["nombre"])
            self.txt_telefono.delete(0, "end")
            self.txt_telefono.insert(0, fila["telefono"])


if __name__ == "__main__":
    raiz = tk.Tk()
    Aplicacion(raiz)
    raiz.mainloop()
