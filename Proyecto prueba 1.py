DESCUENTO = 0.10          
MINIMO_DESCUENTO = 500    


Productos = {
    "Leche": 25,
    "Pan": 15,
    "Huevos": 40,
    "Arroz": 30,
    "Café": 120,
}


Carrito = []



def mostrar_menu():
    print("\n===== TIENDA =====")
    print("1. Ver Productos")
    print("2. Agregar al Carrito")
    print("3. Ver Carrito y total")
    print("4. Vaciar carrito")
    print("5. Salir")


def mostrar_Productos():
    print("\n--- Productos ---")
    for nombre, precio in Productos.items():      
        print(f"{nombre}: ${precio}")


def pedir_cantidad():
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
    if nombre not in Productos:                    
        print("Ese producto no existe.")
        return
    cantidad = pedir_cantidad()
    subtotal = Productos[nombre] * cantidad        
    Carrito.append((nombre, cantidad, subtotal))   
    print(f"Agregado: {cantidad} x {nombre} = ${subtotal}")


def calcular_total():
    total = 0
    for producto, cantidad, subtotal in Carrito:   
        total += subtotal                          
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

    
    if total >= MINIMO_DESCUENTO:
        ahorro = total * DESCUENTO
        total -= ahorro
        print(f"Descuento del 10 %: -${ahorro:.2f}")
    print(f"TOTAL A PAGAR: ${total:.2f}")

    
    distintos = set()
    for producto, cantidad, subtotal in Carrito:
        distintos.add(producto)
    print("Productos distintos:", distintos)


def main():
    opcion = ""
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
