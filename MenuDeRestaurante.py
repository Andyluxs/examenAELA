# Anderson Estuardo Lopez Alvarez
import mysql.connector

# Conexión a MySQL
conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456789",
    database="restaurante"
)
cursor = conexion.cursor()

# Crear tabla si no existe
cursor.execute("""
    CREATE TABLE IF NOT EXISTS menu (
        id INT AUTO_INCREMENT PRIMARY KEY,
        plato VARCHAR(100) NOT NULL
    )
""")
conexion.commit()


def agregar_plato(nombre):
    cursor.execute("INSERT INTO menu (plato) VALUES (%s)", (nombre,))
    conexion.commit()
    print(f"  Plato '{nombre}' agregado correctamente al menú.")


def eliminar_plato(nombre):
    cursor.execute("SELECT * FROM menu WHERE plato = %s", (nombre,))
    if cursor.fetchone():
        cursor.execute("DELETE FROM menu WHERE plato = %s", (nombre,))
        conexion.commit()
        print(f"  Plato '{nombre}' eliminado del menú.")
    else:
        print("  El plato no se encontró en el menú.")


def mostrar_menu():
    cursor.execute("SELECT id, plato FROM menu")
    platos = cursor.fetchall()
    if platos:
        print("\nMenú del Restaurante:")
        for fila in platos:
            print(f"  {fila[0]}. {fila[1]}")
    else:
        print("  No hay platos en el menú.")


# Menú principal
while True:
    print("\nSeleccione una opción:")
    print("1. Agregar un plato")
    print("2. Eliminar un plato")
    print("3. Mostrar el menú actual")
    print("4. Salir")

    opcion = input("Ingrese el número de la opción deseada: ")

    if opcion == "1":
        plato = input("Ingrese el nombre del plato a agregar: ")
        agregar_plato(plato)
    elif opcion == "2":
        plato = input("Ingrese el nombre del plato a eliminar: ")
        eliminar_plato(plato)
    elif opcion == "3":
        mostrar_menu()
    elif opcion == "4":
        print("orales :) ")
        cursor.close()
        conexion.close()
        break






























