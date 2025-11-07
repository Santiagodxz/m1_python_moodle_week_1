#crear la variable "nombre" y almacenar el dato que ingrese el usuario
nombre = input("Ingrese el nombre del producto: ")

#crear la variable "precio" y almacenar el dato que ingrese el usuario
precio = float(input("Ingrese el precio del producto: "))

#verificar que el usuario ingrese un precio válido
while precio <= 0.0 :
    print("Ingrese un precio válido")
    precio = float(input("Ingrese el precio del producto: "))

#crear la variable "cantidad" y almacenar el dato que ingrese el usuario
cantidad = int(input("Ingrese la cantidad: "))

#verificar que el usuario ingrese una cantidad válida
while cantidad <= 0 :
    print("Ingrese una cantidad válida")
    cantidad = int(input("Ingrese la cantidad: "))

#crear una variable "costo_total" con el valor total del producto
costo_total = precio * cantidad

#imprimir el mensaje que se muestra con la descripcion de cada variable y el costo total
print(f"Producto ingresado: {nombre} | Precio unitario: {precio} | Cantidad: {cantidad} | Valor total: {costo_total}")


#El programa toma el nombre de un producto con su precio y la cantidad que se va a almacenar, finalmente muestra el valor total del producto según la cantidad almacenada.