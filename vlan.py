print("=== Verificador de Rango de VLAN ===")

try:
    # Solicitar el ingreso del número de VLAN al usuario
    vlan = int(input("Por favor, ingrese el número de VLAN a consultar: "))
    
    # Evaluar los rangos correspondientes
    if vlan >= 1 and vlan <= 1005:
        print(f"La VLAN {vlan} pertenece al RANGO NORMAL.")
    elif vlan >= 1006 and vlan <= 4094:
        print(f"La VLAN {vlan} pertenece al RANGO EXTENDIDO.")
    elif vlan == 0 or vlan == 4095:
        print(f"El número {vlan} es una VLAN reservada y no se puede utilizar.")
    else:
        print("Número de VLAN inválido. Debe estar en el rango de 1 a 4094.")

except ValueError:
    print("Error: Por favor, ingrese solo números enteros válidos.")