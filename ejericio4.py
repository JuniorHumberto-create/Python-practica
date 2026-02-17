def clasificador_productos():
    print("--- 🏪 Sistema de Inventario y Tasación ---")
    
    try:
        # 1. Entrada de datos
        nombre = input("Nombre del producto: ")
        precio_base = float(input("Precio base ($): "))
        print("Categorías: [tecnología, alimentos, ropa]")
        categoria = input("Categoría: ").lower()

        impuesto = 0
        clasificacion = ""

        # 2. Lógica Anidada (Categoría + Precio)
        if categoria == "tecnología":
            impuesto = 0.18  # 18% de impuesto
            if precio_base > 1000:
                clasificacion = "Tecnología de Lujo"
            else:
                clasificacion = "Tecnología Estándar"

        elif categoria == "alimentos":
            if precio_base > 50:
                impuesto = 0.05  # Gourmet tiene un poco de impuesto
                clasificacion = "Alimento Gourmet"
            else:
                impuesto = 0.00  # Alimentos básicos sin impuestos
                clasificacion = "Canasta Básica"

        elif categoria == "ropa":
            impuesto = 0.10  # 10% de impuesto
            if precio_base > 200:
                clasificacion = "Ropa de Marca/Lujo"
            else:
                clasificacion = "Ropa Casual"
        
        else:
            print("❌ Categoría no reconocida.")
            return

        # 3. Cálculos finales
        monto_impuesto = precio_base * impuesto
        precio_total = precio_base + monto_impuesto

        # 4. Mostrar Factura
        print("\n" + "—" * 35)
        print(f"PRODUCTO: {nombre.upper()}")
        print(f"TIPO:     {clasificacion}")
        print(f"PRECIO:   ${precio_base:,.2f}")
        print(f"IVA ({int(impuesto*100)}%): ${monto_impuesto:,.2f}")
        print("—" * 35)
        print(f"TOTAL A PAGAR: ${precio_total:,.2f}")
        print("—" * 35)

    except ValueError:
        print("❌ Error: El precio debe ser un número.")

# Iniciar el sistema
clasificador_productos()