import random  
import string 

#Variable que se usa para agrupar los caracteres que quiero usar.
agrupacion_de_caracteres = string.ascii_letters + string.digits + string.punctuation 
#print lo uso para lo que ve el usuario
print("===Generador de contraseñas===") 
#aca pido la cantidad con imput y con int lo convierto a un numero entero
cuantos = int(input("¿cuantos caracteres quieres en tu contraseña?"))
#aca va a estar el resultado de la contraseña que genere el programa
password_lista = []
#este lo uso para crear un bucle que se repita por la cantidad de caracteres que quiera generar el usuario
for i in range (cuantos):
    caracter_aleatorio = random.choice(agrupacion_de_caracteres)
    password_lista.append(caracter_aleatorio)
#esta funcion la uso para convertir todo a un solo string 
contraseña_final = "".join (password_lista) 
#el print lo vuelvo a usar para mostrar el resultado 
print ("\n--- resultado ---")
print(f"Tu contraseña generada es: {contraseña_final}")
 