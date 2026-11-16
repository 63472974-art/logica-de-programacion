for i in range(10):
    print("El valor de i es", i)
    
for i in range(2,8):
    print("El valor de i es", i)

for i in range(2,8,3):
    print("El valor de i es", i)
    
power = 1
for expo in range(16):
    print("2 a la potencia de", expo, "es", power)
    power *= 2
    
#break - ejemplo

print("La instrucción break:")
for i in range(1, 6):
    if i == 3:
        break
    print("Dentro del bucle.", i)
print("Fuera del bucle.")


# continue - ejemplo

print("\nLa instrucción continue:")
for i in range(1, 6):
    if i == 3:
        continue
    print("Dentro del bucle.", i)
print("Fuera del bucle.")

largest_number = -99999999
counter = 0

while True:
    number = int(input("Ingresa un número o escribe -1 para finalizar el programa: "))
    if number == -1:
        break
    counter += 1
    if number > largest_number:
        largest_number = number

if counter != 0:
    print("El número más grande es", largest_number)
else:
    print("No has ingresado ningún número.")
    
    i = 1
while i < 5:
    print(i)
    i += 1
else:
    print("else:", i)
    
    
blocks = int(input("Ingresa el número de bloques: "))

#
# Escribe tu código aquí.
#	

print("La altura de la pirámide:", height)
