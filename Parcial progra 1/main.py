from Biblioteca import Funciones_Parcial

lista_codigos = []
lista_nombre = []
lista_precios = []
lista_cantidad_stock = []

opcion = 0


while opcion != 7:

    print("==============================")
    print("SUPERMERCADO PYTHON MARKET")
    print("==============================")
    print("1. Cargar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto por código")
    print("4. Ordenar productos por precio")
    print("5. Mostrar producto con menor stock")
    print("6. Calcular valor total del inventario")
    print("7. Salir")

    opcion = int(input("Ingrese una opcion: "))


    match opcion:

        case 1: 
            Funciones_Parcial.carga_codigos(lista_codigos)
            Funciones_Parcial.carga_nombre(lista_nombre)
            Funciones_Parcial.carga_precio(lista_precios)
            Funciones_Parcial.carga_stock(lista_cantidad_stock)

        case 2:
            Funciones_Parcial.funcion_mostrar(lista_codigos, lista_nombre, lista_precios, lista_cantidad_stock)
        
        case 3:
            Funciones_Parcial.funcion_busqueda(lista_codigos, lista_nombre, lista_precios, lista_cantidad_stock)
        
        case 4:
            Funciones_Parcial.ordenar_array_por_precio(lista_codigos, lista_nombre, lista_precios, lista_cantidad_stock)
        
        case 5:
            Funciones_Parcial.encontrar_menor_stock(lista_codigos, lista_nombre, lista_precios, lista_cantidad_stock)
        
        case 6:
            Funciones_Parcial.calcular_valor_total_inventario(lista_codigos, lista_nombre, lista_precios, lista_cantidad_stock)
        
        case 7:

            print("Muchas Gracias por utilizar el sistema, que tenga Buenas Noches!")