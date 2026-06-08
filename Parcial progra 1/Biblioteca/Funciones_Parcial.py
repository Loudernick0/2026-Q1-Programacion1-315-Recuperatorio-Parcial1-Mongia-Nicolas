
def carga_codigos(lista_codigos): #Funcion para carga de códigos (Recibe 1 lista por parametro y la devuelve con la carga)

    lista_codigos.append(int(input("ingrese el codigo del producto ")))

    return lista_codigos

def carga_nombre(lista_productos): #Funcion para carga de nombres (Recibe 1 lista por parametro y la devuelve con la carga)

    lista_productos.append(input("ingrese el nombre del producto "))

    return lista_productos

def carga_precio(lista_precios): #Funcion para carga de precios (Recibe 1 lista por parametro y la devuelve con la carga)

    lista_precios.append(int(input("ingrese el precio ")))

    return lista_precios

def carga_stock(lista_stock): #Funcion para carga de Stocks (Recibe 1 lista por parametro y la devuelve con la carga)

    lista_stock.append(int(input("ingrese el stock ")))

    return lista_stock

def funcion_mostrar(lista_codigos, lista_nombres, lista_precios, lista_stock): #Funcion de muestreo de productos (Recibe 4 listas por parametro, no devuelve solo printea)

    for i in range (len(lista_codigos)):
        print(f"Codigo: {lista_codigos[i]}")
        print(f"Producto:{lista_nombres[i]}")
        print(f"Precio: {lista_precios[i]}")
        print(f"Stock: {lista_stock[i]}")
    
    return 0

def funcion_busqueda (lista_codigos, lista_nombres, lista_precios, lista_stock): #Funcion de busqueda por codigo (Recibe 4 listas por parametro, no devuelve, solo printea)

    codigo_de_busqueda = int(input("ingrese el codigo de busqueda "))
    encontrado = False

    for i in range (len(lista_codigos)):
        if lista_codigos[i] == codigo_de_busqueda:

            print(f"Codigo: {lista_codigos[i]}")
            print(f"Producto: {lista_nombres[i]}")
            print(f"Precio: {lista_precios[i]}")
            print(f"Stock: {lista_stock[i]}")
            encontrado = True

    if encontrado == False:

     print("codigo incorrecto!")

    return 0



def encontrar_menor_stock (lista_codigos, lista_nombres, lista_precios, lista_stock): #Funcion para encontrar producto con menor Stock (Recibe 4 listas por parametro, printea las 4 en la posicion de menor stock)
    minimo = 0
    flag_primera_vez = True
    indice_menor = 0

    for i in range (len(lista_stock)):
        if flag_primera_vez == True:
            minimo = lista_stock[i]
            indice_menor = i
            flag_primera_vez = False
        else:
            if lista_stock[i] < minimo:
                minimo = lista_stock[i]
                indice_menor = i
                
    print("Producto con menor Stock")
    print(f"Código: {lista_codigos[indice_menor]}")
    print(f"Producto: {lista_nombres[indice_menor]}")
    print(f"Precio: {lista_precios[indice_menor]}")
    print(f"Stock: {lista_stock[indice_menor]}")

    return 0
    

def calcular_valor_total_inventario(codigos, nombres, precios, stocks): #Funcion que calcula el valor total del inventario (recibe 4 listas por parametro, printea los totales de cada producto mas el total final de inventario)
    
    print("VALOR TOTAL DEL INVENTARIO")

    if len(codigos) == 0:
        print("No hay productos cargados.")

    else:
        total = 0
        i = 0

        while i < len(codigos):
            valor_producto = precios[i] * stocks[i]
            total = total + valor_producto

            print(nombres[i], "->", precios[i], "*", stocks[i], "=", valor_producto)

            i += 1

        print("Valor total del inventario: ", total)

def ordenar_array_por_precio(lista_codigos, lista_nombre, lista_precio, lista_stock): #Funcion de Ordenamiento por precio (recibe 4 listas por parametro y las ordena por precio mediante el algoritmo de Bubble_Sort o Burbujeo)
    swap = 0
    for i in range (len(lista_precio)):
        for j in range (len(lista_precio) - 1):
                if lista_precio[j] > lista_precio[j + 1]:
                    swap = lista_codigos[j+1]
                    lista_codigos[j+1] = lista_codigos[j]
                    lista_codigos[j] = swap
                    swap = lista_nombre[j+1]
                    lista_nombre[j+1] = lista_nombre[j]
                    lista_nombre[j] = swap
                    swap = lista_precio[j+1]
                    lista_precio[j+1] = lista_precio[j]
                    lista_precio[j] = swap
                    swap = lista_stock[j+1]
                    lista_stock[j+1] = lista_stock[j]
                    lista_stock[j] = swap

    for i in range (len(lista_codigos)):
        print(f"Codigo: {lista_codigos[i]}")
        print(f"Producto:{lista_nombre[i]}")
        print(f"Precio: {lista_precio[i]}")
        print(f"Stock: {lista_stock[i]}")

    return 0