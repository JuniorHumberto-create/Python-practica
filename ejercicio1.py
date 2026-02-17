def sistema_clasificacion():
    print("--- Sistema de Clasificación de Rendimiento ---")
    
    try:
        # Solicitud de datos
        nota = float(input("Introduce la nota (0-20): "))
        asistencia = float(input("Introduce el porcentaje de asistencia (0-100): "))

        # Validación de rangos
        if not (0 <= nota <= 20) or not (0 <= asistencia <= 100):
            print("❌ Error: Los valores ingresados están fuera de los rangos permitidos.")
            return

        # Lógica de aprobación
        if nota >= 11 and asistencia >= 70:
            resultado = "APROBADO ✅"
            
            # Mención especial
            if nota > 17 and asistencia == 100:
                resultado += "\n¡FELICITACIONES! Has obtenido una Mención Especial por excelencia y puntualidad. 🏆"
        else:
            resultado = "DESAPROBADO ❌"

        # Resultado final
        print("-" * 30)
        print(f"Estado final: {resultado}")
        print("-" * 30)

    except ValueError:
        print("❌ Error: Por favor, ingresa solo números.")

# Ejecutar la función
sistema_clasificacion()