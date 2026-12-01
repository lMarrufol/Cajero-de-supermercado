DESCUENTO = 0.10          # 10 % de descuento
MINIMO_DESCUENTO = 500    # compra mínima para aplicar el descuento


Productos = {
    "Leche": 25,
    "Pan": 15,
    "Huevos": 40,
    "Arroz": 30,
    "Café": 120,
}

# ---------- LISTA ----------
# Cada elemento del Carrito es una TUPLA: (producto, cantidad, subtotal)
Carrito = []


# ---------- FUNCIONES ----------
def mostrar_menu():
    print("\n===== TIENDA =====")
    print("1. Ver Productos")
    print("2. Agregar al Carrito")
    print("3. Ver Carrito y total")
    print("4. Vaciar carrito")
    print("5. Salir")


def mostrar_Productos():
    print("\n--- Productos ---")
    for nombre, precio in Productos.items():      # BUCLE FOR sobre el diccionario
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


def agregar_al_Carrito():
    nombre = input("Producto: ").strip().capitalize()
    if nombre not in Productos:                    # CONDICIONAL
        print("Ese producto no existe.")
        return
    cantidad = pedir_cantidad()
    subtotal = Productos[nombre] * cantidad        # operador aritmético
    Carrito.append((nombre, cantidad, subtotal))   # se agrega una TUPLA
    print(f"Agregado: {cantidad} x {nombre} = ${subtotal}")


def calcular_total():
    total = 0
    for producto, cantidad, subtotal in Carrito:   # desempaqueta cada tupla
        total += subtotal                          # operador de asignación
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

    # CONDICIONAL con operador de comparación
    if total >= MINIMO_DESCUENTO:
        ahorro = total * DESCUENTO
        total -= ahorro
        print(f"Descuento del 10 %: -${ahorro:.2f}")
    print(f"TOTAL A PAGAR: ${total:.2f}")

    # SET: productos distintos que hay en el Carrito (sin repetir)
    distintos = set()
    for producto, cantidad, subtotal in Carrito:
        distintos.add(producto)
    print("Productos distintos:", distintos)


def main():
    opcion = ""
    # BUCLE WHILE: el menú se repite hasta elegir "Salir"
    while opcion != "5":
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
            print("¡Gracias por tu compra!")
        else:
            print("Opción no válida.")


main()
