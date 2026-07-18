import random

print("== Juego: El Ahorcado ==\n")
palabras = ["python", "codigo", "computadora", "juego", "programacion", "julian"]
palabra_secreta = random.choice(palabras)

progreso = ["_"] * len(palabra_secreta)
vidas = 6 

while "_" in progreso and vidas > 0: 
    
    print(f"palabra actual: {' '.join(progreso)}")  
    print(f"vidas restantes: {vidas}\n")

    letra = input("Ingresa una letra: ").lower()

    if letra in palabra_secreta:
        print(f"Bien hecho! la letra '{letra}' esta.")
        for i in range(len(palabra_secreta)):
            if palabra_secreta[i] == letra:
                progreso[i] = letra  
    else:
        print(f"Lo siento amigo, la letra '{letra}' no esta ")
        vidas -= 1

if "_" not in progreso:
    print(f"\n Buena bro, adivino la palbra:  {palabra_secreta}")
else:
    print(f"\n Eres una tonta, la palabra era: {palabra_secreta}") 