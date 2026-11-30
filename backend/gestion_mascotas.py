import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog
import sqlite3
import os

# Base de datos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "petshop.db")
conexion = sqlite3.connect(DB_PATH)
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS mascotas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    especie TEXT,
    raza TEXT,
    precio REAL,
    stock INTEGER
)
""")

conexion.commit()

# Función guardar
def guardar():
    # Validar campos vacíos
    if (not nombre.get().strip() or
        not especie.get().strip() or
        not raza.get().strip() or
        not precio.get().strip() or
        not stock.get().strip()):

        messagebox.showwarning(
            "Datos incompletos",
            "Por favor, complete todos los campos."
        )
        return

    # Validar precio
    try:
        precio_valor = float(precio.get())
    except ValueError:
        messagebox.showerror(
            "Error",
            "El precio debe ser un número."
        )
        return

    # Validar stock
    try:
        stock_valor = int(stock.get())
    except ValueError:
        messagebox.showerror(
            "Error",
            "El stock debe ser un número entero."
        )
        return

    # Validar valores positivos
    if precio_valor <= 0:
        messagebox.showerror(
            "Error",
            "El precio debe ser mayor que cero."
        )
        return

    if stock_valor < 0:
        messagebox.showerror(
            "Error",
            "El stock no puede ser negativo."
        )
        return

    # Guardar en la base de datos
    cursor.execute("""
    INSERT INTO mascotas(nombre, especie, raza, precio, stock)
    VALUES (?, ?, ?, ?, ?)
    """, (
        nombre.get().strip(),
        especie.get().strip(),
        raza.get().strip(),
        precio_valor,
        stock_valor
    ))

    conexion.commit()

    messagebox.showinfo(
        "Éxito",
        "Mascota guardada correctamente"
    )

    # Limpiar campos
    nombre.delete(0, tk.END)
    especie.delete(0, tk.END)
    raza.delete(0, tk.END)
    precio.delete(0, tk.END)
    stock.delete(0, tk.END)


    

# Ventana
ventana = tk.Tk()
ventana.title("PETSHOP - Gestión de Mascotas")
ventana.geometry("600x400")

tk.Label(ventana, text="Nombre").pack()
nombre = tk.Entry(ventana)
nombre.pack()

tk.Label(ventana, text="Especie").pack()
especie = tk.Entry(ventana)
especie.pack()

tk.Label(ventana, text="Raza").pack()
raza = tk.Entry(ventana)
raza.pack()

tk.Label(ventana, text="Precio").pack()
precio = tk.Entry(ventana)
precio.pack()

tk.Label(ventana, text="Stock").pack()
stock = tk.Entry(ventana)
stock.pack()

tk.Button(
    ventana,
    text="Guardar",
    command=guardar
).pack(pady=10)
def eliminar_mascota():
    try:
        id_mascota = simpledialog.askinteger(
            "Eliminar mascota",
            "Ingrese el ID de la mascota que desea eliminar:"
        )

        if id_mascota is None:
            return

        cursor.execute(
            "SELECT * FROM mascotas WHERE id = ?",
            (id_mascota,)
        )

        mascota = cursor.fetchone()

        if mascota is None:
            messagebox.showwarning(
                "No encontrada",
                "No existe una mascota con ese ID."
            )
            return

        confirmar = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Desea eliminar a {mascota[1]}?"
        )

        if confirmar:
            cursor.execute(
                "DELETE FROM mascotas WHERE id = ?",
                (id_mascota,)
            )

            conexion.commit()

            messagebox.showinfo(
                "Éxito",
                "Mascota eliminada correctamente."
            )

    except Exception as e:
        messagebox.showerror(
            "Error",
            f"No se pudo eliminar la mascota:\n{e}"
        )
def editar_mascota():
    try:
        id_mascota = simpledialog.askinteger(
            "Editar mascota",
            "Ingrese el ID de la mascota que desea editar:"
        )

        if id_mascota is None:
            return

        cursor.execute(
            "SELECT * FROM mascotas WHERE id = ?",
            (id_mascota,)
        )

        mascota = cursor.fetchone()

        if mascota is None:
            messagebox.showwarning(
                "No encontrada",
                "No existe una mascota con ese ID."
            )
            return

        nuevo_nombre = simpledialog.askstring(
            "Editar mascota",
            f"Nombre actual: {mascota[1]}\nIngrese el nuevo nombre:"
        )

        if nuevo_nombre is None:
         return

        nueva_especie = simpledialog.askstring(
            "Editar mascota",
            f"Especie actual: {mascota[2]}\nIngrese la nueva especie:"
        )

        if nueva_especie is None:
            return

        nueva_raza = simpledialog.askstring(
            "Editar mascota",
            f"Raza actual: {mascota[3]}\nIngrese la nueva raza:"
        )

        if nueva_raza is None:
            return

        nuevo_precio = simpledialog.askfloat(
            "Editar mascota",
            f"Precio actual: {mascota[4]}\nIngrese el nuevo precio:"
        )

        if nuevo_precio is None:
            return

        nuevo_stock = simpledialog.askinteger(
            "Editar mascota",
            f"Stock actual: {mascota[5]}\nIngrese el nuevo stock:"
        )

        if nuevo_stock is None:
            return

        cursor.execute(
            """
            UPDATE mascotas
            SET nombre = ?, especie = ?, raza = ?, precio = ?, stock = ?
            WHERE id = ?
            """,
            (
                nuevo_nombre,
                nueva_especie,
                nueva_raza,
                nuevo_precio,
                nuevo_stock,
                id_mascota
            )
        )

        conexion.commit()

        messagebox.showinfo(
        "Éxito",
        "Mascota actualizada correctamente."
    )

    except Exception as e:
        messagebox.showerror(
        "Error",
        f"No se pudo editar la mascota:\n{e}"
    )
def ver_mascotas():
    cursor.execute("SELECT * FROM mascotas")
    mascotas = cursor.fetchall()

    ventana_mascotas = tk.Toplevel(ventana)
    ventana_mascotas.title("Mascotas registradas")
    ventana_mascotas.geometry("600x400")

    for mascota in mascotas:
        texto = (
            f"ID: {mascota[0]} | "
            f"Nombre: {mascota[1]} | "
            f"Especie: {mascota[2]} | "
            f"Raza: {mascota[3]} | "
            f"Precio: ${mascota[4]:,.0f} | "
            f"Stock: {mascota[5]}"
        )

        tk.Label(
            ventana_mascotas,
            text=texto,
            anchor="w"
        ).pack(fill="x", padx=10, pady=5)

tk.Button(
    ventana,
    text="Ver mascotas",
    command=ver_mascotas
).pack(pady=10)

tk.Button(
    ventana,
    text="Eliminar mascota",
    command=eliminar_mascota
).pack(pady=10)
tk.Button(
    ventana,
    text="Editar mascota",
    command=editar_mascota
).pack(pady=10)
ventana.mainloop()