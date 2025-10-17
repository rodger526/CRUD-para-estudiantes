import sqlite3

# Conectar a la base de datos
conn = sqlite3.connect('estudiantes.db')
cursor = conn.cursor()

# Crear tabla
cursor.execute('''
CREATE TABLE IF NOT EXISTS estudiantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    edad INTEGER,
    carrera TEXT
)
''')
conn.commit()

# Funciones CRUD
def agregar_estudiante(nombre, edad, carrera):
    cursor.execute('INSERT INTO estudiantes (nombre, edad, carrera) VALUES (?, ?, ?)', (nombre, edad, carrera))
    conn.commit()

def listar_estudiantes():
    cursor.execute('SELECT * FROM estudiantes')
    return cursor.fetchall()

def actualizar_estudiante(id, nombre, edad, carrera):
    cursor.execute('UPDATE estudiantes SET nombre=?, edad=?, carrera=? WHERE id=?', (nombre, edad, carrera, id))
    conn.commit()

def eliminar_estudiante(id):
    cursor.execute('DELETE FROM estudiantes WHERE id=?', (id,))
    conn.commit()

# Menú simple
while True:
    print("\n1. Agregar\n2. Listar\n3. Actualizar\n4. Eliminar\n5. Salir")
    opcion = input("Selecciona una opción: ")
    
    if opcion == "1":
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))
        carrera = input("Carrera: ")
        agregar_estudiante(nombre, edad, carrera)
    elif opcion == "2":
        for e in listar_estudiantes():
            print(e)
    elif opcion == "3":
        id = int(input("ID del estudiante: "))
        nombre = input("Nuevo nombre: ")
        edad = int(input("Nueva edad: "))
        carrera = input("Nueva carrera: ")
        actualizar_estudiante(id, nombre, edad, carrera)
    elif opcion == "4":
        id = int(input("ID del estudiante: "))
        eliminar_estudiante(id)
    elif opcion == "5":
        break
    else:
        print("Opción inválida")
