# Se crea un ciclo While para calcular varios productos si el usuario desea hacerlo
while True:
    #Se pide el nombre del producto
    nombre = input("Ingresa el nombre del producto: ")
    #Se pide el precio del producto
    precio = float(input("Ingresa el precio del producto: "))
    #Ciclo While en el que si el usuario ingresa un valor negativo, sale error y vuelve a preguntar
    while precio < 0:
        print("Error: Intentalo de nuevo")
        precio = float(input("Ingresa el precio del producto: "))
    #Se pide la cantidad
    cantidad = int(input("Ingresa la cantidad: "))
    #Ciclo While en el que si el usuario ingresa un valor negativo, sale error y vuelve a preguntar
    while cantidad < 0:
        print("Error: Intentalo de nuevo")
        cantidad = int(input("Ingresa la cantidad: "))
    #Se calcula el valor total del producto ingresado
    costo_total = precio * cantidad

    #Imprime nombre, precio, cantidad y valor total del producto ingresado
    print(f"Producto ingresado: {nombre} | Precio unitario: {precio} | Cantidad: {cantidad} | Valor total: {costo_total}")

    #Pregunta al usuario si desea registrar otro producto, si no, sale del bucle
    go_on = input("Desea agregar otro producto? (s/n): ").lower()
    if go_on != 's':
        break

#El programa calcula el costo total de un producto ingresado por el usuario en el cual se multiplica su precio por la cantidad, al final se da toda la informacion y si el usuario desea puede ingresar otro producto para hacer el calculo