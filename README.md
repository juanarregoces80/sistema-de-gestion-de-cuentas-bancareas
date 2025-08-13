# 📄 README – Sistema Bancario en Python

## 📌 Descripción
Este es un programa en Python que simula un **sistema bancario básico**, permitiendo realizar operaciones como creación de cuentas, depósitos, retiros, solicitudes de crédito, pagos y cancelaciones de cuentas. Toda la información se almacena en un diccionario en memoria.

---

## 🛠 Requisitos
- Python 3.7 o superior
- No requiere librerías externas

---

## ⚙️ Funcionalidades
1. **Crear cuenta** → Registra un nuevo cliente con sus datos personales y productos bancarios.
2. **Depositar dinero** → Añade saldo a cuentas de ahorros, corriente o DCT.
3. **Solicitar crédito** → Otorga un crédito de vivienda o automóvil.
4. **Retirar dinero** → Extrae saldo de cuentas si hay fondos suficientes.
5. **Pagar cuota de crédito** → Reduce el saldo pendiente de un crédito.
6. **Cancelar cuenta** → Elimina toda la información de un cliente.
7. **Salir** → Cierra el programa.

---

## 📂 Estructura de datos
La información de los clientes se guarda en un diccionario `banco` con esta forma:

```python
{
    "cedula": {
        "nombre": "...",
        "email": "...",
        "edad": "...",
        "contacto": {
            "movil": "...",
            "fijo": "..."
        },
        "ubicacion": {
            "pais": "...",
            "departamento": "...",
            "ciudad": "...",
            "direccion": "..."
        },
        "portafolio": {
            "cuenta_ahorros": 0.0,
            "cuenta_corriente": 0.0,
            "dct": 0.0,
            "credito_vivienda": 0.0,
            "credito_auto": 0.0
        }
    }
}
```

---

## ▶️ Ejecución
Guarde el archivo como `sistema_bancario.py` y ejecute:

```bash
python sistema_bancario.py
```

Luego siga las instrucciones del menú interactivo.

---

## ⚠️ Notas
- Los datos se almacenan solo en memoria y se pierden al cerrar el programa.
- Este código es un prototipo con fines educativos, no apto para uso bancario real.
