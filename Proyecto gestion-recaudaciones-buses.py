# -*- coding: utf-8 -*-
"""
Created on Tue Jul  8 18:30:11 2025

@author: o23235
"""

import random


def solicitarCantidadBusesLineas():
 
  cantidadMaximaBuses = 80
  cantidadMaximaLineas = 40

  numerosValidos = False

  while numerosValidos == False:
  
    cantidadBuses = int(input("Ingresa la cantidad de buses: "))
    cantidadLineas = int(input("Ingresa la cantidad de lineas: "))
   
    if cantidadBuses <= 0 or cantidadLineas <= 0:
      print("Los valores ingresados deben ser mayores a 0")
   
    elif cantidadBuses > cantidadMaximaBuses or cantidadLineas > cantidadMaximaLineas:
      print("Los valores exceden al maximo: buses " +
            str(cantidadMaximaBuses) + " y lineas " +
            str(cantidadMaximaLineas))
   
    else:
      numerosValidos = True

  return cantidadBuses, cantidadLineas



def calcularMontoAleatorio():
  monto = random.randint(5000, 12000)
  return monto



def generarMatrizRecaudaciones(cantidadBuses, cantidadLineas):
  matriz = []
  for i in range(1, cantidadBuses + 1):
    fila = []
    for j in range(1, cantidadLineas + 1):
    
      recaudacion = calcularMontoAleatorio()
      fila.append(recaudacion)
    matriz.append(fila)
  return matriz



def calcularRecaudacionTotalBus(bus):
  recaudacionTotal = 0
  for i in range(len(bus)):
   
    recaudacionTotal = recaudacionTotal + bus[i]
  return recaudacionTotal



def encontrarBusMayorRecaudacionTotal(matriz):
  maximaRecaudacion = 0
  numeroBus = 0
  for i in range(len(matriz)):
  
    recaudacionTotalBus = calcularRecaudacionTotalBus(matriz[i])
  
    if maximaRecaudacion < recaudacionTotalBus:
      maximaRecaudacion = recaudacionTotalBus
     
      numeroBus = i + 1
  return numeroBus, maximaRecaudacion


def encontrarBusMayorRecaudacionPorLinea(matriz):
  cantBuses = len(matriz)
  cantLineas = len(matriz[0])
  
  for j in range(cantLineas):
   
    mayorRecaudacion = 0
  
    busesConMayorRecaudacion = []
    for i in range(cantBuses):
     
      recaudacionActual = matriz[i][j]
   
      if recaudacionActual > mayorRecaudacion:
        mayorRecaudacion = recaudacionActual
       
        busesConMayorRecaudacion = [i + 1]  
     
      elif recaudacionActual == mayorRecaudacion:
        busesConMayorRecaudacion.append(i + 1)
    print("De la línea " + str(j + 1) + " el o los buses con mayor recaudacion son: "
          , busesConMayorRecaudacion, " con " + str(mayorRecaudacion) + " soles")


def encontrarLineaMenorRecaudacionPorBus(matriz):
  cantBuses = len(matriz)
  cantLineas = len(matriz[0])

  for i in range(cantBuses):
  
    menorRecaudacion = matriz[i][0]
   
    lineasConMenorRecaudacion = [1]  

    for j in range(1, cantLineas):
     
      recaudacionActual = matriz[i][j]
     
      if recaudacionActual < menorRecaudacion:
        menorRecaudacion = recaudacionActual
       
        lineasConMenorRecaudacion = [j + 1]
   
      elif recaudacionActual == menorRecaudacion:
        lineasConMenorRecaudacion.append(j + 1)

    print("Del bus " + str(i + 1) + " la o las lineas con menor recaudacion son: "
          , lineasConMenorRecaudacion, " con " + str(menorRecaudacion) + " soles")


def intercambiarRecaudaciones(matriz):
  buscaFila = int(input("Ingrese el numero de linea de la Operacion: "))
  buscaFila = buscaFila - 1
  if buscaFila > len(matriz):
    print("La linea ingresada es mayor a la cantidad de lineas")
  elif buscaFila <= 0:
    print("La fila tiene que tener un valor mayor a 0")
  else:
    lineaSeleccionada = []
    for i in range(len(matriz)):
      lineaSeleccionada.append(matriz[i][buscaFila])
    print(f"Esta ha sido la linea seleccionada: {lineaSeleccionada}")
    primBus = int(
        input(
            "Seleccione la posicion del primer bus (La lista empieza con valor 0): "
        ))
    if 0 <= primBus <= len(lineaSeleccionada) - 1:
      secBus = int(
          input(
              "Seleccione la posicion del segundo bus (La lista empieza con valor 0): "
          ))
      if 0 <= secBus <= len(lineaSeleccionada) - 1 and secBus != primBus:
        matriz[primBus][buscaFila], matriz[secBus][buscaFila] = matriz[secBus][
            buscaFila], matriz[primBus][buscaFila]
        nuevafila = []
      for x in range(len(matriz)):
        nuevafila.append(matriz[x][buscaFila])
      print(f"La nueva fila es {nuevafila}")
    else:
      print("Valor ingresado no es valido")


def ordenarBusesPorRecaudacion(matriz):

  listaRecaudaciones = []
  for i in range(len(matriz)):
    recaudacion = calcularRecaudacionTotalBus(matriz[i])
    listaRecaudaciones.append((i + 1, recaudacion))
  
  for i in range(len(listaRecaudaciones)):
    for j in range(0, len(listaRecaudaciones) - i - 1):
      if listaRecaudaciones[j][1] < listaRecaudaciones[j + 1][1]:
        listaRecaudaciones[j], listaRecaudaciones[j + 1] = listaRecaudaciones[
            j + 1], listaRecaudaciones[j]
 
  print("Buses ordenados de mayor a menor recaudación:")
  for bus, monto in listaRecaudaciones:
    print("Bus", bus, "→ S/.", monto)


def mostrarMenu():
  print("********************* Menu de funciones *********************")
  print("1. Mostrar el bus que más recaudó en total de la empresa")
  print("2. Encontrar el bus con mayor recaudación por línea")
  print("3. Determinar la línea con menor recaudación por bus")
  print("4. Ordenar buses de mayor a menor recaudación")
  print("5. Buscar recaudación de un bus en una línea")
  print("6. Intercambiar recaudaciones")
  print("7. Suma de recaudaciones en una línea")
  print("8. Salir")
  print("*************************************************************")
  opcion = int(input("Selecciona una opción: "))
  return opcion


def buscarRecaudacionBusLinea(matriz):
  bus = int(input("Ingresa el número de bus a buscar: "))
  linea = int(input("Ingresa el número de línea a buscar: "))
  if bus < 1 or bus > len(matriz) or linea < 1 or linea > len(matriz[0]):
    print("El número de bus o línea está fuera del rango.")
  else:
   
    for i in range(len(matriz)):
      if i == bus - 1:
        for j in range(len(matriz[i])):
          if j == linea - 1:
            print("El bus", bus, "en la línea", linea, "recaudó: S/.",
                  matriz[i][j])


def sumaRecaudacionesLinea(matriz, buscaFila):
  if len(matriz) == 1:
    return matriz[0][buscaFila]
  else:
    return matriz[len(matriz) - 1][buscaFila] + sumaRecaudacionesLinea(
        matriz[:-1], buscaFila)



def main():
  print("********************* Bienvenido! *********************")
  print("Para empezar, determinaremos las variables de la empresa")
  
  cantBuses, cantLineas = solicitarCantidadBusesLineas()
 
  matriz = generarMatrizRecaudaciones(cantBuses, cantLineas)
  
  while True:
    opcion = mostrarMenu()
    if opcion == 1:
     
      busMayorRecaudacion, maximaRecaudacion = encontrarBusMayorRecaudacionTotal(matriz)
      print("El bus numero " + str(busMayorRecaudacion) + " fue el que mas dinero recaudo con un total de " 
            + str(maximaRecaudacion) + " soles.")
      
    elif opcion == 2:
      encontrarBusMayorRecaudacionPorLinea(matriz)
    elif opcion == 3:
      encontrarLineaMenorRecaudacionPorBus(matriz)
    elif opcion == 4:
      ordenarBusesPorRecaudacion(matriz)
    elif opcion == 5:
      buscarRecaudacionBusLinea(matriz)
    elif opcion == 6:
        intercambiarRecaudaciones(matriz)
    elif opcion == 7:
        buscaFila = int(input("Ingrese el numero de linea de la Operacion"))
        buscaFila = buscaFila -1
        if buscaFila>len(matriz):
            print ("La linea ingresada es mayor a la cantidad de lineas")
        elif buscaFila <=0:
            print ("La fila tiene que tener un valor mayor a 0")
        else:
            sumaRecaudacionesLinea (matriz,buscaFila)
        print ("La suma de la fila es:", sumaRecaudacionesLinea (matriz,buscaFila))
    elif opcion == 8:
      print("Fin del programa.")
      break
    else:
      print("Opción inválida. Intente nuevamente.")
  
if __name__ == "__main__":
  main()
