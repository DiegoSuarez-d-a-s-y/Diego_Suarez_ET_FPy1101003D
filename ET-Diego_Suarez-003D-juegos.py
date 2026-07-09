juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
    }
# codigo : [titulo,plataforma,genero,casificacion,multiplayer,editor]
# codigo : [precio,stock]

#def MENU
def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")
def leer_opcion():
    while True:
        try:
            opcion = int(input("Inserte su opcion aqui ->> "))
            if opcion <= 0 or opcion > 6:
                raise ValueError
            else:
                return opcion
        except ValueError:
            print("Ingrese un numero entero, no se permiten numeros mayores al 6 y menores al 0. Al igual que valores decimales.")
#def OPCIONES
def stock_plataforma(lista_juegos,lista_inventario,plataforma):
    plataforma_minuscula = plataforma.lower()
    contador_de_stock = 0
    for codigo in lista_juegos:
        if lista_juegos[codigo][1].lower() == plataforma_minuscula:
            contador_de_stock += lista_inventario[codigo][1]
    if contador_de_stock != 0:
        print(f"La plataforma {plataforma} tiene {contador_de_stock} juegos en stock.")
    else:
        print(f"No se encontro stock disponible para la plataforma {plataforma}")
def busqueda_precio(lista_juegos,lista_inventario,p_min,p_max):
    for codigo in lista_inventario:
        if lista_inventario[codigo][0] >= p_min and lista_inventario[codigo][0] <= p_max:
            coincidencias = [lista_juegos[codigo][0], codigo]
            print(f"Nombre: {coincidencias[0]}\t Codigo: {codigo}")
def buscar_codigo(lista_juegos,codigo):
    for i in lista_juegos:
        if i == codigo:
            return True
    return False
def actualizar_precio(lista_inventario,codigo,nuevo_precio):
    lista_inventario[codigo][1] = nuevo_precio
#def val
def validar_string(string): #TITULO,PLATAFORMA,GENERO,EDITOR
    string_no_espacio = string.strip()
    return len(string_no_espacio) > 0

def validar_clasificacion(clasificacion):
    clasificacion_upper = clasificacion.upper()
    if clasificacion_upper == "E":
        return True
    elif clasificacion_upper == "T":
        return True
    elif clasificacion_upper == "M":
        return True
    else:
        return False

def validar_multiplayer(opcion):
    opcion_val = opcion.lower()
    if opcion_val == "s":
        return True
    elif opcion_val == "n":
        return False
    else:
        return -1




#PRUEBAS
print(buscar_codigo(juegos,"G006"))
#busqueda_precio(juegos,inventario,0,95000) RESPLVER APP
#\\\~~~ Principal ~~~///#
from time import time
while True:
    menu()
    match leer_opcion():
        case 1 :
            plataforma = input("Ingrese la plataforma que desea buscar stock ->> ")
            stock_plataforma(juegos,inventario,plataforma)
            pass
        case 2 :
            try:
                p_min = float(input("Ingrese el rango minimo ->> "))
                if p_min < 0:
                    raise
                p_max = float(input("Ingrese el rango maximo ->> "))
                if p_max < p_min or p_max < 0:
                    raise
                busqueda_precio(juegos,inventario,p_min,p_max)
            except ValueError:
                print("No puede ingresar letras y valores menores a 0")
            pass
        case 3 :
            codigo = input("Inserte el codigo de su juego")
            if buscar_codigo(juegos,codigo):
                actualizar_precio(inventario,codigo,nuevo_precio)
            pass
        case 4 :
            pass
        case 5 :
            pass
        case 6 :
            break
            pass