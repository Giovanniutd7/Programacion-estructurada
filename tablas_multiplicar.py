'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Sin estructuras de control
  2.- Sin funciones

'''

numero=int(input("selecciona el numero a multiplicar"))

print(f"{numero} x 1 = {numero * 1}")
print(f"{numero} x 2 = {numero * 2}")
print(f"{numero} x 3 = {numero * 3}")
print(f"{numero} x 4 = {numero * 4}")
print(f"{numero} x 5 = {numero * 5}")
print(f"{numero} x 6 = {numero * 6}")
print(f"{numero} x 7 = {numero * 7}")
print(f"{numero} x 8 = {numero * 8}")
print(f"{numero} x 9 = {numero * 9}")
print(f"{numero} x 10 = {numero * 10}")

'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- con estructuras de control
  2.- Sin funciones

'''



print("\033c")

tabla = int(input("Elige una tabla de multiplicar "))

limite = int(input("hasta que numero desas multiplicar"))

print(f"\n tabla del  {tabla}")

for i in range(1, limite + 1):
    resultado = tabla * i
    print(f"{tabla} x {i} = {resultado}")


'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- sin estructuras de control
  2.- con funciones

'''

def tabla(num_tabla,n):
    multi=num_tabla*n
    print(f"{num_tabla}  x {n}  = {multi} ")
    n+=1
    return n



num_tabla=int(input("Numero de tabla de multiplicar"))

num=1 

n=tabla(num_tabla,num)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)


'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- con estructuras de control
  2.- con funciones

'''

def tabla(num_tabla,n):
    multi=num_tabla*n
    print(f"{num_tabla}  x {n}  = {multi} ")
    n+=1
    return n


num_tabla=int(input("Numero de tabla de multiplicar"))

num=1 

for i in range(10,0,-1):
    n=tabla(num_tabla,n)
    
    

 




