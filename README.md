# Cajero-de-supermercado
Programa que funciona cómo carrito de supermercado sencillo, en un apartado subí la carpeta Proyecto prueba 1 ya que fue lo primero que hice del carrito de supermercado pero no tenía tantas opciones solamente tenía 5 opciones 
def mostrar_menu():
    print("\n===== TIENDA =====")
    print("1. Ver Productos")
    print("2. Agregar al Carrito")
    print("3. Ver Carrito y total")
    print("4. Vaciar carrito")
    print("5. Salir")
    Y entonces fue cuando hice Proyecto 2 que fue ya la versión definitiva del primera con más opciones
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
En el programa igualmente puse en un comentario lo nuevo que puse pero para hacerlo lo más comprensible posible, en la primera prueba que hice, puse la opción 1 que era ver productos, y te muestra una lista de productos definidas por mí solamente, la segunda opción ya te muestra agregar al carrito un producto, y al elegirlo en el programa te va a pedir el producto y luego la cantidad para poder agregarlo, en la tercera muestra todo los productos y las veces que lo pediste con más producto en caso de haber pedido más, opción 4 solamente es vacíar el carrito haciendo que se borre la lista con len de lo ya guardado, la quinta opción, te da la oportunidad de agregar producto ya por tu cuenta y se verá reflejado guardado en la lista, te va a pedir el nombre del nuevo producto y el precio nuevo que le vas a poner, en la sexta opción te dejará cambiar el precio de un producto, te pedirá el nombre del producto y te dirá su precio actual, y ya lo podrás cambiar, la séptima opción te dejará eliminar un producto en específico con esto lo quitaras de la tupla creada con todas las cantidades que pediste, en la octava opción te calculara tus productos comprados la cantidad de veces pedidos y el total, y preguntará con cuanto pagarás en caso de decirle de más la cantidad, hará la operación para dar cambio y finalmente la novena opción es simplemente salir del programa
