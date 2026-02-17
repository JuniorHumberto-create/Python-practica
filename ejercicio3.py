def verificador_temporal():
    print("--- 🗓️ Verificador de Año y Edad ---")
    
    try:
        # 1. Entrada de datos
        anio_nacimiento = int(input("¿En qué año naciste? (Ejemplo: 2005): "))
        anio_actual = 2026 # Estamos en el año 2026
        
        # 2. Lógica de Año Bisiesto
        # Un año es bisiesto si es divisible por 4, 
        # PERO no por 100, A MENOS que también sea divisible por 400.
        es_bisiesto = False
        if (anio_nacimiento % 4 == 0 and anio_nacimiento % 100 != 0) or (anio_nacimiento % 400 == 0):
            es_bisiesto = True

        # 3. Cálculo de Edad
        edad = anio_actual - anio_nacimiento

        # --- RESULTADOS ---
        print("\n" + "="*30)
        
        # Informe del año
        if es_bisiesto:
            print(f"🌟 El año {anio_nacimiento} ¡FUE BISIESTO! (Tuvo 366 días).")
        else:
            print(f"📅 El año {anio_nacimiento} fue un año común (365 días).")

        # Informe de edad
        print(f"🎂 Tienes (o cumplirás) {edad} años en este 2026.")

        if edad >= 18:
            print("✅ Eres MAYOR DE EDAD. ¡Puedes votar y conducir!")
        elif edad < 0:
            print("🚀 ¡Vienes del futuro! Ese año aún no ocurre.")
        else:
            print("👦 Eres MENOR DE EDAD. Aún te falta un poco para las responsabilidades de adulto.")
            
        print("="*30)

    except ValueError:
        print("❌ Por favor, ingresa un número de año válido.")

verificador_temporal()