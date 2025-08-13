


banco = {}

def crear_cuenta():
    print("\n=== CREAR CUENTA ===")
    cc = input("Cédula: ")
    if cc in banco:
        print("⚠️ Ya existe una cuenta con esa cédula.")
        return
    
    nombre = input("Nombre completo: ")
    email = input("Email: ")
    edad = input("Edad: ")
    movil = input("Teléfono móvil: ")
    fijo = input("Teléfono fijo: ")
    pais = input("País: ")
    departamento = input("Departamento: ")
    ciudad = input("Ciudad: ")
    direccion = input("Dirección: ")

    
    cuenta_ahorros = 0.0
    cuenta_corriente = 0.0
    dct = 0.0
    credito_vivienda = 0.0
    credito_auto = 0.0

    banco[cc] = {
        "nombre": nombre,
        "email": email,
        "edad": edad,
        "contacto": {
            "movil": movil,
            "fijo": fijo
        },
        "ubicacion": {
            "pais": pais,
            "departamento": departamento,
            "ciudad": ciudad,
            "direccion": direccion
        },
        "portafolio": {
            "cuenta_ahorros": cuenta_ahorros,
            "cuenta_corriente": cuenta_corriente,
            "dct": dct,
            "credito_vivienda": credito_vivienda,
            "credito_auto": credito_auto
        }
    }
    print("🫂 Cuenta creada exitosamente.")

def depositar():
    print("\n=== DEPOSITAR DINERO ===")
    cc = input("Cédula: ")
    if cc not in banco:
        print("☠︎ Cuenta no encontrada.")
        return
    
    tipo = input("Tipo de cuenta (cuenta_ahorros / cuenta_corriente / dct): ")
    if tipo not in banco[cc]["portafolio"]:
        print(" Tipo de cuenta no válido.")
        return
    
    monto = float(input("Monto a depositar: "))
    banco[cc]["portafolio"][tipo] += monto
    print(f"💰 Depósito exitoso. Nuevo saldo en {tipo}: {banco[cc]['portafolio'][tipo]}")

def solicitar_credito():
    print("\n=== SOLICITAR CRÉDITO ===")
    cc = input("Cédula: ")
    if cc not in banco:
        print("☠︎ Cuenta no encontrada.")
        return
    
    tipo = input("Tipo de crédito (credito_vivienda / credito_auto): ")
    if tipo not in banco[cc]["portafolio"]:
        print("☠︎ Tipo de crédito no válido.")
        return
    
    monto = float(input("Monto del crédito: "))
    banco[cc]["portafolio"][tipo] += monto
    print(f"🏦 Crédito aprobado. Saldo de {tipo}: {banco[cc]['portafolio'][tipo]}")

def retirar():
    print("\n=== RETIRAR DINERO ===")
    cc = input("Cédula: ")
    if cc not in banco:
        print("☠︎ Cuenta no encontrada.")
        return
    
    tipo = input("Tipo de cuenta (cuenta_ahorros / cuenta_corriente / dct): ")
    if tipo not in banco[cc]["portafolio"]:
        print("☠︎ Tipo de cuenta no válido.")
        return
    
    monto = float(input("Monto a retirar: "))
    if banco[cc]["portafolio"][tipo] >= monto:
        banco[cc]["portafolio"][tipo] -= monto
        print(f"💸 Retiro exitoso. Nuevo saldo en {tipo}: {banco[cc]['portafolio'][tipo]}")
    else:
        print("☠︎ Fondos insuficientes.")

def pagar_cuota():
    print("\n=== PAGAR CUOTA CRÉDITO ===")
    cc = input("Cédula: ")
    if cc not in banco:
        print("☠︎ Cuenta no encontrada.")
        return
    
    tipo = input("Tipo de crédito (credito_vivienda / credito_auto): ")
    if tipo not in banco[cc]["portafolio"]:
        print("☠︎ Tipo de crédito no válido.")
        return
    
    monto = float(input("Monto a pagar: "))
    banco[cc]["portafolio"][tipo] -= monto
    print(f"💳 Pago exitoso. Nuevo saldo de {tipo}: {banco[cc]['portafolio'][tipo]}")

def cancelar_cuenta():
    print("\n=== CANCELAR CUENTA ===")
    cc = input("Cédula: ")
    if cc in banco:
        del banco[cc]
        print("✅ Cuenta eliminada.")
    else:
        print("☠︎ Cuenta no encontrada.")

def menu():
    while True:
        print("\n===== SISTEMA 🔰A.B BANCARIO =====")
        print("1️⃣. Crear cuenta")
        print("2️⃣. Depositar dinero")
        print("3️⃣. Solicitar crédito")
        print("4️⃣. Retirar dinero")
        print("5️⃣. Pagar cuota crédito")
        print("6️⃣. Cancelar cuenta")
        print("7️⃣. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            crear_cuenta()
        elif opcion == "2":
            depositar()
        elif opcion == "3":
            solicitar_credito()
        elif opcion == "4":
            retirar()
        elif opcion == "5":
            pagar_cuota()
        elif opcion == "6":
            cancelar_cuenta()
        elif opcion == "7":
            print("📛 Gracias por usar el sistema.")
            break
        else:
            print("🔰 Opción inválida.")


menu()