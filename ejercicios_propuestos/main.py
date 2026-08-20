import random
import parametros

lista_centro = []
with open("centro.csv", "r") as archivo:
    for linea in archivo:
        lista_centro.append(tuple((linea.strip()).split(',')))   
lista_centro = tuple(lista_centro)
lista_recintos = []
with open("recintos.csv", "r") as archivo:
    for linea in archivo:
        lista_recintos.append((linea.strip()).split(','))
lista_animales = []
with open("centro.csv", "r") as archivo:
    for linea in archivo:
        lista_animales.append((linea.strip()).split(','))  

stack = ["Consola"]       
def consola(centro):
    print(f"""=== DCCRescate ===
    Jornada actual: {centro[3]}
    Créditos: {centro[1]} | Reputación: {centro[2]}""")
    print()
    lista = ["Ver estado del centro", "Ver recintos y animales", "Iniciar jornada", "Liberar un animal", "Guardar cambios", "Salir"]
    for n in range(len(lista)):
        print(f"[{n+1}] {lista[n]}")
    
    print(f"Elija una de las opciones: ")
    opciones = int(input())
    return opciones

def estado_centro(centro):
    for n in range(len(centro)):
        print(f"[{n+1}] {centro[n]}")
    print()
    print(f"Si quiere regresar, introduzca el número 1.")
    regresar = int(input())
    if regresar == 1:
        stack.pop()
def mostrar_recinto(centro, recinto, stack):
    existe = False
    for n in range(len(recinto)):
        if centro[0] == recinto[n][0]:
            existe = True
            nombre,ambiente,capacidad,limpieza,instalacion = recinto[n]
            print(f"""-Nombre: {nombre}
            -Ambiente: {ambiente}
            -Capacidad: {capacidad}
            -Limpieza: {limpieza}
            -Instalación: {instalacion}""")
            print()
            print(f"Si quiere regresar, introduzca el número 1.")
            regresar = int(input())
            if regresar == 1:
                stack.pop()
    if existe == False:
        print(f"No se encuentra {centro[0]} en el registro.")
        print()
        print(f"Si quiere regresar, introduzca el número 1.")
        regresar = int(input())
        if regresar == 1:
            stack.pop()
        
def inicio_jornada(centro, animales, stack):
    animal_ayudar = []
    animal_ayudar.append(random.choice(parametros.Parametros["NOMBRES"]))
    animal_ayudar.append(random.choice(("mamíferos", "ave")))
    animal_ayudar.append(
    random.randint(0, parametros.Parametros["EDAD_MAXIMA_SOLICITUD"]))
    animal_ayudar.append(
    random.randint(parametros.Parametros["SALUD_MINIMA_SOLICITUD"], parametros.Parametros["SALUD_MAXIMA_SOLICITUD"])
)

    print(f"""=== Nueva solicitud ===
    Nombre: {animal_ayudar[0]}
    Tipo: {animal_ayudar[1]}
    Salud: {animal_ayudar[2]}
    Hambre: {animal_ayudar[3]}""")
    
    print(f"""
    [1] Admitir en el centro
    [2] Derivar a otro centro
    [3] Rechazar la solicitud""")
    
    solicitud_aceptada = False
    while solicitud_aceptada == False:
        opcion_jornada = int(input("Elija una de las opciones: "))

        if opcion_jornada == 1:
            if parametros.Parametros["COSTO_ADMISION"] > int(centro[1]):
                print("No es posible realizar esta acción, seleccione otra.")
            else:
                solicitud_aceptada = True
        elif opcion_jornada == 2:
            if parametros.Parametros["COSTO_DERIVACION"] > int(centro[1]):
                print("No es posible realizar esta acción, seleccione otra.")
            else:
                solicitud_aceptada = True
        elif opcion_jornada == 3:
            print(f"No ha perdido créditos. Su reputación ha disminuido en {parametros.Parametros['PERDIDA_POR_RECHAZO']}")
            solicitud_aceptada = True
        else:
            print("Opción inválida. Seleccione 1, 2 o 3.")
    
def opciones_consola(opciones, centro, recinto, animales, stack):
    if opciones == 1:
        for n in range(len(centro)):
            print(f"[{n+1}] {centro[n]}")
    elif opciones == 2:
        mostrar_recinto(centro,recinto, stack)
    elif opciones == 3:
        inicio_jornada(centro, animales)
        
        
while len(stack) > 0:
    
    if stack[-1] == "Consola":
        opciones = consola(lista_centro[1])
        if opciones == 1:
            stack.append("Estado Centro")
        elif opciones == 2:
            stack.append("Recinto/Animales")
        elif opciones == 3:
            stack.append("Jornada")
        elif opciones == 6:
            stack.pop()
    
    elif stack[-1] == "Estado Centro":
        estado_centro(lista_centro[1])
    elif stack[-1] == "Recinto/Animales":
        mostrar_recinto(lista_centro[1],lista_recintos, stack)
    elif stack[-1] == "Jornada":
        inicio_jornada(lista_centro[-1], lista_animales, stack)
        
       
        
        
        
        
        

  
