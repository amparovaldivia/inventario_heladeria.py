tabla_sabores = [
    {"nombre": "Chocolate", "precio": 2.5, "cantidad_existencia": 100},
    {"nombre": "Vainilla",  "precio": 2.0, "cantidad_existencia": 80},
    {"nombre": "Fresa",     "precio": 3.0, "cantidad_existencia": 70}
]

def agregar_sabor(nombre,precio,cantidad):
    tabla_sabores.append({'nombre':nombre, 'precio':precio, 'cantidad_existencia':cantidad})
    
    return 


def leer_lista_sabores(tabla_sabores): #procedimiento
    print('[' + ','. join(map(str, tabla_sabores))+']')

def buscar_sabor(nombre):
    for sabor in tabla_sabores:
        if sabor['nombre'].lower()==nombre.lower():
            print(sabor)
            return sabor
        #return None
    print('no existe el sabor' )

def insertar_sabor(nombre,precio,cantidad,index):
    tabla_sabores.insert(index,{'nombre':nombre, 'precio':precio, 'cantidad_existencia':cantidad})
    #index indice numerico, podria servir para insetar un sabor en helados de leche o agua.
    return tabla_sabores
def borrar_sabor(nombre):
    sabor = buscar_sabor(nombre)
    try:
        tabla_sabores.remove(sabor)
    except:
        print('no es posible borrar el sabor')
    return tabla_sabores

def sacar_sabor(index):
    tabla_sabores.pop(index)
    return tabla_sabores

def limpiar_lista():
    tabla_sabores.clear()
    return tabla_sabores

def contar_sabores(tabla_sabores):
    contar=len(tabla_sabores)
    return contar
input('sistema de inventario heladeria Frosty Delights#' )

while True:
    while True:
        try:
            opcion1=int(input('si quiere agregar un sabor presione 1, continuar 2'))
            if opcion1<=0 or opcion1 >2:
                print('el numero debe ser 1 para agregar o 2 para continuar')
                continue
        except  ValueError:
            print("Error: Debe ingresar un numero 1 o 2.")
            continue
        break
    if opcion1==1:

        while True:  
            
            nombre=input('Para agregar un sabor ingrese el nombre: ') 
            if nombre != "":    
                break            
            print("Error: El nombre no puede estar vacío.")
        while True:
            try:
                precio=float(input('Ingrese precio: '))
                if precio<=0 :
                    print('el numero debe ser mayor a 0')
                    continue
                break
            except  ValueError:
                print("Error: Debe ingresar un numero decimal.")
            continue
        while True:
            try:
                cantidad=int(input('Ingrese cantidad: '))
                break
            except  ValueError:
                print("Error: Debe ingresar un numero.")
                continue

        resultado_busqueda=buscar_sabor(nombre)
        if resultado_busqueda != None:
            print(f'El sabor {nombre} ya existe en el inventario.')
        else:
            # Si no existe, agregar
            agregar_sabor(nombre, precio, cantidad)
            print(f'Sabor {nombre} agregado.')

        leer_lista_sabores(tabla_sabores)
    while True:
        try:
            opcion=int(input('si desea borrar un sabor presione 1, si quiere contar los sabores presione 2'))
            if opcion<=0 or opcion >2:
                print('el numero debe ser 1 para borrar o 2 para contar sabores')
                continue
        except ValueError:
            print("Error: Debe ingresar un número entero mayor a 0 y menor a 3")
            continue # Vuelve al menú
        break
    if opcion==1:
        print('que sabor quiere borrar')
        sabor_a_borrar=input('sabor:' )
        borrar_sabor(sabor_a_borrar)
        leer_lista_sabores(tabla_sabores)
    else:
        print(contar_sabores(tabla_sabores))