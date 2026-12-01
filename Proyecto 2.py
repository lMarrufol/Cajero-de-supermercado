Productos = {
    "Leche": 25,
    "Pan": 15,
    "Huevos": 40,
    "Arroz": 30,
    "Café": 120,
    "Galleta": 50,
}

#  LISTA 
# Cada elemento del Carrito es una TUPLA: (producto, cantidad, subtotal)
Carrito = []


# ---------- FUNCIONES ----------
def mostrar_menu():
    print("\n===== TIENDA =====")
    print("1. Ver Productos")
    print("2. Agregar al Carrito")
    print("3. Ver Carrito y total")
    print("4. Vaciar carrito")
    print("5. Agregar un producto nuevo a la tienda")      # opción nueva
    print("6. Cambiar el precio de un producto")           # opción nueva
    print("7. Quitar un producto del Carrito")             # opción nueva
    print("8. Pagar")                                      # opción nueva
    print("9. Salir")

def mostrar_Productos():
    print("\n--- Productos ---")
    for nombre, precio in Productos.items():      # bucle for sobre el diccionario
        print(f"{nombre}: ${precio}")


def pedir_cantidad():
    # BUCLE WHILE: repite hasta que la cantidad sea un entero positivo
    while True:
        try:
            cantidad = int(input("Cantidad: "))
        except ValueError:
            print("Escribe un número entero.")
            continue
        if cantidad > 0:
            return cantidad
        print("La cantidad debe ser mayor que cero.")


def pedir_precio():
    # Igual que pedir cantidad, pero para el precio de un producto
    while True:
        try:
            precio = int(input("Precio: $"))
        except ValueError:
            print("Escribe un número entero.")
            continue
        if precio > 0:
            return precio
        print("El precio debe ser mayor que cero.")


def agregar_al_Carrito():
    nombre = input("Producto: ").strip().capitalize()
    if nombre not in Productos:                    # condicional
        print("Ese producto no existe.")
        return
    cantidad = pedir_cantidad()
    subtotal = Productos[nombre] * cantidad        # operador aritmético
    Carrito.append((nombre, cantidad, subtotal))   # se agrega una tupla
    print(f"Agregado: {cantidad} x {nombre} = ${subtotal}")


def calcular_total():
    total = 0
    for producto, cantidad, subtotal in Carrito:   # desempaqueta cada tupla
        total += subtotal                          # operador de asignación
    return total


def calcular_total_final():
    total = calcular_total()
    return total


def mostrar_Carrito():
    if len(Carrito) == 0:
        print("El Carrito está vacío.")
        return

    print("\n--- Carrito ---")
    for producto, cantidad, subtotal in Carrito:
        print(f"{producto} x{cantidad}: ${subtotal}")

    total = calcular_total()
    print(f"Subtotal: ${total}")

    # SET: productos distintos que hay en el Carrito (sin repetir)
    distintos = set()
    for producto, cantidad, subtotal in Carrito:
        distintos.add(producto)
    print("Productos distintos:", distintos)


# Opciones nuevas
def agregar_producto_nuevo():
    nombre = input("Nombre del producto nuevo: ").strip().capitalize()
    if nombre == "":
        print("El nombre no puede estar vacío.")
    elif nombre in Productos:
        print("Ese producto ya existe. Usa la opción 6 para cambiar su precio.")
    else:
        precio = pedir_precio()
        Productos[nombre] = precio                 # se agrega al diccionario
        print(f"Producto agregado: {nombre} a ${precio}")


def cambiar_precio():
    nombre = input("¿A qué producto le cambiarás el precio? ").strip().capitalize()
    if nombre not in Productos:
        print("Ese producto no existe.")
    else:
        print(f"Precio actual de {nombre}: ${Productos[nombre]}")
        Productos[nombre] = pedir_precio()         # se actualiza el valor
        print("Precio actualizado.")


def quitar_del_Carrito():
    if len(Carrito) == 0:
        print("El Carrito está vacío.")
        return

    print("\n--- Carrito ---")
    # enumerate nos da el número de cada elemento (empezando en 1)
    for numero, (producto, cantidad, subtotal) in enumerate(Carrito, 1):
        print(f"{numero}. {producto} x{cantidad}: ${subtotal}")

    try:
        numero = int(input("Número del producto a quitar: "))
    except ValueError:
        print("Escribe un número entero.")
        return

    if 1 <= numero <= len(Carrito):
        quitado = Carrito.pop(numero - 1)          # quita el elemento de la lista
        print(f"Se quitó {quitado[0]} del Carrito.")
    else:
        print("Ese número no está en el Carrito.")


def pagar():
    if len(Carrito) == 0:
        print("El Carrito está vacío.")
        return

    total = calcular_total_final()
    print(f"Total a pagar: ${total:.2f}")

    # BUCLE WHILE: pide dinero hasta que alcance (o escribes 0 para cancelar)
    while True:
        try:
            pagado = float(input("¿Con cuánto pagas? (0 para cancelar): $"))
        except ValueError:
            print("Escribe un número.")
            continue

        if pagado == 0:
            print("Pago cancelado.")
            return
        if pagado >= total:
            cambio = pagado - total
            print(f"Cambio: ${cambio:.2f}")
            print("¡Gracias por tu compra!")
            Carrito.clear()                        # el Carrito queda vacío
            return
        print("El dinero no alcanza. Intenta de nuevo.")


def main():
    opcion = ""
    # BUCLE WHILE: el menú se repite hasta elegir "Salir"
    while opcion != "9":
        mostrar_menu()
        opcion = input("Elige una opción: ")

        if opcion == "1":
            mostrar_Productos()
        elif opcion == "2":
            agregar_al_Carrito()
        elif opcion == "3":
            mostrar_Carrito()
        elif opcion == "4":
            Carrito.clear()
            print("Carrito vaciado.")
        elif opcion == "5":
            agregar_producto_nuevo()
        elif opcion == "6":
            cambiar_precio()
        elif opcion == "7":
            quitar_del_Carrito()
        elif opcion == "8":
            pagar()
        elif opcion == "9":
            print("¡Hasta luego!")
        else:
            print("Opción no válida.")


main()
