#programa que pida ingresar 10 numeros, contar cuantos son pares y cuantos impares, y calcular promedio

#variables
pares = 0 
impares = 0
promedio = 0
suma = 0

#ingreso de 10 numeros
for i in range(10):
    numero = int(input("Ingrese un numero: "))
    suma += numero
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

promedio = suma / 10

#mensajes 
print("Total de numeros pares: ", pares)
print("Total de numeros impares: ", impares)
print("Promedio de los numeros: ", promedio)