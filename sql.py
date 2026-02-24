import sqlite3
from colorama import Fore, Back, Style, init
conexion = sqlite3.connect("productos.db")
cursor = conexion.cursor()
print("Conexion establecida exitosamente.")
cursor.execute('''
    CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    descripcion TEXT,
    cantidad INTEGER,
    precio REAL NOT NULL,
    categoria TEXT)
''')

def obtener_productos():
    cursor.execute('SELECT * FROM productos')
    productos = cursor.fetchall()
    return productos

def insertarProducto(producto):
    cursor.execute('''
    INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
    VALUES (?, ?, ?, ?, ?)
    ''', (producto[0], producto[1], producto[2], producto[3], producto[4])
    )
    conexion.commit()

def buscarProductoXNombre(nombre):
    cursor.execute('SELECT * FROM productos WHERE nombre = ?', (nombre,))
    productos = cursor.fetchall()
    return productos

def buscarXID(id):
    cursor.execute('SELECT * FROM productos WHERE id = ?', (id,))
    productos = cursor.fetchall()
    return productos

def buscarProductoXcategoria(categoria):
    cursor.execute('SELECT * FROM productos WHERE categoria = ?', (categoria,))
    productos = cursor.fetchall()
    return productos

def eliminarXID(id):
    cursor.execute('DELETE FROM productos WHERE ID = ?', (id,))
    conexion.commit()
    print(cursor)
    if cursor.rowcount > 0:
        print(Back.GREEN + "Producto eliminado correctamente" + Back.RESET)
    else:
        print(Back.RED + "No se encontro ningun producto con ese ID" + Back.RESET)

def eliminarXNombre(nombre):
    cursor.execute('DELETE FROM productos WHERE nombre = ?', (nombre,))
    conexion.commit()
    print(cursor)
    if cursor.rowcount > 0:
        print(Back.GREEN + "Producto eliminado correctamente" + Back.RESET)
    else:
        print(Back.RED + "No se encontro ningun producto con ese nombre" + Back.RESET)

def actualizarProducto(id, producto):
    cursor.execute("""
        UPDATE productos
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
        WHERE id = ?
    """, (producto[0], producto[1], producto[2], producto[3], producto[4], id))

    conexion.commit()

def obtener_stock_bajo(minimo):
    cursor.execute("""
        SELECT * FROM productos
        WHERE cantidad <= ?
        ORDER BY cantidad ASC
    """, (minimo,))
    
    return cursor.fetchall()