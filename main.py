from clases.cliente import Cliente
from clases.inventario import Inventario
from clases.mascotas import Gato, Perro
from clases.producto import Producto
from clases.venta import Venta

def registrar_mascota():
    tipo = input("Ingrese el tipo de mascota (Gato/Perro): ").strip().lower()
    nombre = input("Nombre de la mascota: ")
    edad = int(input("Edad de la mascota: "))
    salud = input("Estado de salud de la mascota: ")
    precio = float(input("Precio de la mascota: "))

    if tipo == "perro":
        raza = input("Raza del perro: ")
        nivel_de_energia = input("Nivel de energía del perro: ")
        mascota = Perro(nombre, edad, salud, precio, raza, nivel_de_energia)
    elif tipo == "gato":
        raza = input("Raza del gato: ")
        independencia = input("Nivel de independencia del gato: ")
        mascota = Gato(nombre, edad, salud, precio, raza, independencia)
    else:
        print("Tipo de mascota no reconocido")
        return None
    
    return mascota

def registrar_cliente():
    nombre = input("Nombre del Cliente: ")
    direccion = input("Direccion del Cliente: ")
    telefono = input("Telefono del cliente: ")
    cliente = Cliente(nombre, telefono, direccion)  
    return cliente

def registrar_producto():
    nombre = input("Nombre del producto: ")
    categoria = input("Categoria del producto: ")
    precio = float(input("Precio del producto: "))
    cantidad = int(input("Cantidad de productos: "))
    producto = Producto(nombre, categoria, precio, cantidad)
    return producto

def registrar_venta(clientes, inventario):
    nombre_cliente = input("Nombre del Cliente: ")
    cliente = next((c for c in clientes if c.nombre == nombre_cliente), None)
    if not cliente:
        print("Cliente no encontrado")
        return

    productos = []
    while True:
        nombre_producto = input("Nombre del producto (Deje en vacio para finalizar): ")
        if not nombre_producto:
            break

        producto = next((p for p in inventario.lista_de_productos if p.nombre == nombre_producto), None)
        if producto:
            productos.append(producto)
        else:
            print("Producto no encontrado")

    if productos:
        venta = Venta(cliente, productos)
        venta.registrar_venta()
        print("La venta ha sido registrada con exito")
    else:
        print("No se ha podido registrar la venta por falta de productos")


def mostrar_menu():
    print("\n --- Menu de gestion de patas felices ---")
    print("1. Registrar Mascota")
    print("2. Registrar Cliente")
    print("3. Registrar Producto")
    print("4. Registrar Venta")
    print("5. Mostrar informacion de Mascotas")
    print("6. Mostrar informacion de Clientes")
    print("7. Mostrar informacion de Productos")
    print("8. Generar alerta de inventario")
    print("9. Salir")

def main():
    mascotas = []
    clientes = [] # Corregido a plural
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")
    
        if opcion == "1":
            mascota = registrar_mascota()
            if mascota:
                mascotas.append(mascota)
                print("Mascota registrada con exito")

        elif opcion == "2":
            cliente = registrar_cliente()
            if cliente:
                clientes.append(cliente) # Corregido para usar la lista plural
                print("Cliente registrado con éxito")
        
        elif opcion == "3":
            producto = registrar_producto()
            if producto:
                inventario.agregar_producto(producto)
                print("Producto registrado con éxito")

        elif opcion == "4":
            registrar_venta(clientes, inventario)

        elif opcion == "5":
            for m in mascotas:
                print(m.mostrar_informacion())
                if isinstance(m, Perro) or isinstance(m, Gato):
                    print(m.mostrar_caracteristicas())

        elif opcion == "6":
            for c in clientes:
                print(c.mostrar_informacion())
        
        elif opcion == "7":
            for p in inventario.lista_de_productos:
                print(p.mostrar_informacion())
        
        elif opcion == "8":
            umbral_minimo = int(input("Ingrese el umbral mínimo del inventario: "))
            print(inventario.generar_alerta(umbral_minimo))

        elif opcion == "9":
            print("Saliendo del sistema...... Gracias por usar Patas Felices APP")
            break
        else:
            print("Opcion no valida, intente nuevamente.")
            
if __name__ == "__main__":
    main()