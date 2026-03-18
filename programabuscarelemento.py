
def crearArreglo():
    
    arreglonums = []
    
    nums_elementos = int(input("¿Cuántos elementos podrá guardar el arreglo?: "))
    
    for i in range(nums_elementos):
        elemento = int(input(f"Ingrese el número {i + 1}: "))
        arreglonums.append(elemento)
    
    
    buscarnumero(arreglonums)


def buscarnumero(arreglo):
    num_abuscar = int(input("Ingrese el número deseado a buscar en la lista: "))
    
    arreglo.sort()

    izquierda = 0
    derecha = len(arreglo) - 1
    
    
    encontrado = False

    while encontrado == False and izquierda <= derecha:
        
        medio = (izquierda + derecha) // 2
        
        
        if arreglo[medio] == num_abuscar:
            encontrado = True
           
            print(f"El número {num_abuscar} está en la posición {medio} (índice de la lista ordenada).")
            break

        elif arreglo[medio] > num_abuscar:
            derecha = medio - 1
        else:
            izquierda = medio + 1

    
    if not encontrado:
        print(f"El número {num_abuscar} NO está en la lista.")



crearArreglo()
