my_list = [10,1,8,3,5] # se crea la lista my_list con 5 elementos
total=0                # se crea una variable total con el valor inicial de 0

for i in range(len(my_list)): # se hace un recorrido del 0 al 4 (5),indexando 
                             # valores de la lista my_list (10,1,8,3,5)
    total += my_list[i]      # se declara la variable total,sumando a la misma
                            # variable,el valor de i de la lista 
     
print(total)               # se muetra el ultimo valor de total

#El segundo aspecto del bucle for
my_list = [10, 1, 8, 3, 5]
total = 0

for i in my_list:
    total += i

print(total)

#intercambio de valor de dos variables 
variable_1 = 10
variable_2 = 15
variable_1=variable_2
variable_2=variable_1
print(variable_1,variable_2)

my_list = [10, 1, 8, 3, 5]

my_list[0], my_list[4] = my_list[4], my_list[0]
my_list[1], my_list[3] = my_list[3], my_list[1]

print(my_list)

# LAB 
# Paso 1: Crea una lista vacía llamada beatles
beatles = []
print("Paso 1:", beatles)

# Paso 2: Agrega a John Lennon, Paul McCartney y George Harrison con append()
beatles.append("John Lennon")
beatles.append("Paul McCartney")
beatles.append("George Harrison")
print("Paso 2:", beatles)

# Paso 3: Usa un bucle for y append() para pedir al usuario que agregue a Stu Sutcliffe y Pete Best
for i in range(2):
    nuevo_miembro = input("Ingresa el nombre del miembro de la banda (Stu Sutcliffe / Pete Best): ")
    beatles.append(nuevo_miembro)
print("Paso 3:", beatles)

# Paso 4: Usa la instrucción del para eliminar a Stu Sutcliffe y Pete Best
del beatles[-1]  # Elimina el último elemento (Pete Best)
del beatles[-1]  # Elimina el nuevo último elemento (Stu Sutcliffe)
print("Paso 4:", beatles)

# Paso 5: Usa insert() para agregar a Ringo Starr al principio de la lista
beatles.insert(0, "Ringo Starr")
print("Paso 5:", beatles)

# Comprobación final de longitud
print("Los Fab", len(beatles))

    