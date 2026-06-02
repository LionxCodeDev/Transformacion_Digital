
# Definicion de la funcion para calcular el promedio, recibe como parametro la lista
def calcularPromedio(lista):
    #Calculamos el promedio, sum suma toda la lista, len obtiene la longitud de la lista
    promedio = sum(lista) / len(lista)
    print(f"El promedio es: {promedio}")

# Definicion de la funciona leer numero para cada posicion
def leerNumero(num: int) -> int:
    num = int(input(f"Ingresa el numero[{num}]: "))
    return num

def main():
    print("Programa para calcular el promedio de 5 numeros\n")

    # Definimos el tamaño fijo de la lista
    n = 5
    # Igualamos la lista al tamaño, poniendo todos los valores en 0
    lista = [0] * n

    #Recorremos la lista de 1 en 1 con un for
    for i in range(n):
        # Lllamamos a la funcion 
        numero = leerNumero(i+1)
        # Agregamos a la lista el numero con la misma posicion
        lista[i] = numero
    
    #Llamamos a la funcion calcularPromedio
    calcularPromedio(lista)


if __name__ == "__main__":
    main()