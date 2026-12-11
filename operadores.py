my_list = [10, 8, 6, 4, 2]
new_list = my_list[:3]
                            # Se crea la lista new_list y toma valores de
                            # de la anterior lista my_list : Unicamente desde el índice
                            # 0 hasta 3 - 1 esto detallada en la rebanada my_list[:3]
print(new_list)             # Por ello el resultado será 10, 8 , 6

# Rebanada sin final (End)
my_list = [10, 8, 6, 4, 2]
new_list = my_list[3:]
                            # Se crea la lista new_list y toma valores de
                            # de la anterior lista my_list : Los valores serán desde el índice
                            # 3 hasta la longitud de la lista (5) por ello el resultado
                            # será [4,2]
print(new_list)

# Más sobre la instrucción del
my_list = [10, 8, 6, 4, 2]
del my_list[1:3]            # Con la instrucción del y rebanada se eleminará
                            # los indices 1 y 3-1 (2), Dando como resultado
                            # [8,6]

print(my_list)

# Eliminar todos los elementos a la vez
my_list = [10, 8, 6, 4, 2]
del my_list[:]  # con la rebanada vacia se eliminarán todos los elementos
print(my_list)

#Eliminacion de una lista
my_list = [10, 8, 6, 4, 2]
del my_list[:]          #Elimina la lista
print(my_list)          #Muestra la lista pero sale error por que ya no existe la lista

# Los operadores in y not in
my_list = [0, 3, 12, 8, 2]

print(5 in my_list)     #Verifica si el elemento 5 esta almacenada
print(5 not in my_list) #Verifica si el elemento no esta en la lista
print(12 in my_list)    #Verifica si el elemento 12 esta almacenado

# PROGRAMA SIMPLE CON LISTA
my_list = [17, 3, 11, 5, 1, 9, 7, 15, 13]
largest = my_list[0]  # se declara la cariable supuesto mayor y tedra como valor 0 de la lista en este caso valdra 12

for i in my_list:    # se hace el recorrido desde el indice 1 hasta el ultimo
    if i > largest:  # si i = 3 es mayor a supuesto mayor 
        largest = i  # cuando es verdadero supuesto maor valdra i cuando sea falso seguira con el bucle 

print(largest)

# Eliminar números repetidos sin modificar la lista original
my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
new_list = []

for number in my_list:
    if number not in new_list:
        new_list.append(number)

print(new_list)