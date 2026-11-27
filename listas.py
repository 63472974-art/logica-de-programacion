numeros = [10,5,7,2,1]
numeros1=10
numeros2=5
numeros3=7
numeros4=2
numeros5=1

#indexacion de listas 

numeros=[10,5,7,2,1] 
print("contenido de la lista: ", numeros) 
print(numeros[2])

numeros=[10,5,7,2,1]
print("contenido de la lista: ", numeros) 
numeros[0] = 111
print("Nuevo contenido de la lista: ", numeros) 
numeros[1] = numeros[4]  # Copiando el valor del quinto elemento al segundo elemento.
print("Nuevo contenido de la lista:", numeros)  # Imprimiendo el contenido de la lista actual.
print("\nLongitud de la lista:", len(numeros))  # Imprimiendo la longitud de la lista.

del numeros[1]
print(len(numeros))
print(numeros)

print(numeros[1])

numeros = [111, 7, 2, 1]
print(numeros[-1])

lista_sombrero = [1, 2, 3, 4, 5]
lista_sombrero[2]= int(input("ingrese el numero : "))
del lista_sombrero[-1]
print(lista_sombrero)
print("longitud de la lista:", len(lista_sombrero))

