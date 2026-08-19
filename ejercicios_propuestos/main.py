lista = []
with open("centro.csv", "r") as archivo:
    for linea in archivo:
        lista.append((linea.strip()).split(','))   
        
def consola(centro):
    print(f"""=== DCCRescate ===
    Jornada actual: {centro[3]}
    Créditos: {centro[1]} | Reputación: {centro[2]}""")
    print()
    lista = ["Ver estado del centro", "Ver recintos y animales", "Iniciar jornada", "Liberar un animal", "Guardar cambios", "Salir"]
    for n in range(len(lista)):
        print(f"[{n+1}] {lista[n]}")

consola(lista[1])       
