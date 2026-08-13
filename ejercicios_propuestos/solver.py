import os
archivo = os.listdir('puzles')
for n in range(len(archivo)):
  print(f"{n+1}. {archivo[n]}")
elegido = int(input("Sudoku seleccionado: ")) -1
ruta= 'puzles/' + archivo[elegido]

no_resuelto = open(ruta)
lista= []
for casilla in no_resuelto.readlines():
  casilla = casilla.strip() 
  fila_actual = []
  for n in range(len(casilla)):
    numero = int(casilla[n])
    fila_actual.append(numero)
  lista.append(fila_actual)

def es_valido(tablero, fila, columna, numero):
  fila_revisar = tablero[fila]
  columna_revisar = []
  caja = []
  fila_inicial= (fila//3) *3
  columna_inicial = (columna//3)*3
  for n in range(fila_inicial, fila_inicial+3):
    caja_fila = tablero[n]
    for i in range(columna_inicial, columna_inicial+3):
      caja.append(caja_fila[i])
  for f in tablero:
      columna_revisar.append(f[columna])
  if numero not in fila_revisar and numero not in columna_revisar and numero not in caja:
    return True
  return False

def poner_numero(tablero, fila, columna, numero):
    if es_valido(tablero, fila, columna, numero):
        tablero[fila][columna] = numero
        return True
    return False

def encontrar_vacia(tablero):
  for n in range(9):
      for i in range(9):
        if tablero[n][i]== 0:
          return n,i
  return None

def resolver(tablero):
  resultado = encontrar_vacia(tablero)

  if resultado is None:
    return True
  fila, columna = resultado
  for n in range(9):
    prueba= poner_numero(tablero, fila, columna, n+1)
    if prueba:
      if resolver(tablero):
        return True
      else: 
        tablero[fila][columna] = 0
  return False

resolver(lista)

for lineas in lista:
  final = ""
  for numeros in lineas:
    final += str(numeros) +" " 
  print(final)
