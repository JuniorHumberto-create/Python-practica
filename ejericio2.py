def validar_acceso():
    # "Base de Datos" simulada
    DB_USUARIO = "admin01"
    DB_PASS = "12345"
    
    print("--- 🔐 Sistema de Seguridad y Roles ---")
    
    # 1. Primer nivel: Identificación
    usuario = input("Usuario: ")
    password = input("Contraseña: ")

    # Lógica Anidada de Validación
    if usuario == DB_USUARIO and password == DB_PASS:
        print("\n✅ Credenciales confirmadas. Iniciando sesión...")
        
        # 2. Segundo nivel: Asignación de Rol
        print("\nRoles disponibles: [admin, editor, visitante]")
        rol = input("Ingrese su rol: ").lower()

        print("-" * 30)
        print(f"RESUMEN DE PRIVILEGIOS ({rol.upper()}):")

        # 3. Tercer nivel: Permisos según rol
        if rol == "admin":
            print("- Acceso total al sistema")
            print("- Gestión de usuarios y contraseñas")
            print("- Modificación de base de datos")
            print("- Ver reportes financieros")
            
        elif rol == "editor":
            print("- Crear y editar contenido")
            print("- Moderar comentarios")
            print("- Ver estadísticas de tráfico")
            print("⚠️ Permiso denegado: Configuración del sistema")
            
        elif rol == "visitante":
            print("- Lectura de artículos")
            print("- Descarga de recursos públicos")
            print("⚠️ Permiso denegado: Edición y Administración")
            
        else:
            print("❌ Rol no reconocido. Se le asignarán permisos de 'Solo Lectura' por seguridad.")
            
    else:
        # Fallo en el primer nivel
        if usuario != DB_USUARIO:
            print("❌ Error: El usuario no existe.")
        else:
            print("❌ Error: Contraseña incorrecta.")

# Ejecutar el sistema
validar_acceso()