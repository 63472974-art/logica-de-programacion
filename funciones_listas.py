my_list = [10, 8, 6, 4, 2] # crea una lista con 5 elementos 
new_list = my_list[1:3]     # crea otra lista donde sus elementos seran el indice 1 y indice 3 - 1 = 2
print(new_list)             # se muestra elementos de la lista 

# Copiando la lista completa.
list_1 = [1,8,4]
list_2 = list_1[:] # se crea una lista ,donde toma todos los elementos de la lista anterior o declarada
list_1[0] = 2
print(list_2)

# Copiando parte de la lista.
my_list = [10, 8, 6, 4, 2]
new_list = my_list[3:4]
print(new_list)

my_list = [10, 8, 6, 4, 2] # crea una lista con 5 elementos 
new_list = my_list[:3]    # se crea una lista ,igualando a elementos  de lista my_list,los elementos se toman son desde el indice 0 hasta el indece 3 -1=2
print(new_list)             # la salida de la consola sera 10,8,6

