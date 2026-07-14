0while True: 

    print("=== Calculadora de Propinas ===") 

    cuentaString = input("Ingresa el total de tu cuenta: ")
    cuenta = float(cuentaString) 
    personas = input("cuantas personas son?")



    porcentaje = float(input("Ingresa el porcentaje de propina (ej: 10): "))

    if porcentaje > 100: 
        print ("no se puede calcular")  
    else: 
        
        propina = cuenta * (porcentaje / 100)

        total_a_pagar = cuenta + propina  

        conversion_personas = int (personas) 
        division_personas = (total_a_pagar/conversion_personas)
    
        print("\n--- Resultado ---")
        print(f"subtotal:{cuenta:,.2f}")
        print(f"cuanto le toca a cada uno {division_personas:,.2f}") 
        print(f"Propina ({porcentaje:.0f}%): ${propina:,.2f}")
        print(f"Total a pagar: ${total_a_pagar:,.2f}") 






