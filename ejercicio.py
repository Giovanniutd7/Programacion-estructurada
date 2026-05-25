
total_trabajadores = 0
monto_total_neto = 0.0

continuar = "si"

print("SISTEMA DE CONTROL DE SUELDOS ")

while continuar.lower() == "si":
   
    nombre = input("\nIngrese el nombre del trabajador: ")
    horas_trabajadas = int(input("Ingrese el número de horas trabajadas: "))
    sueldo_por_hora = float(input("Ingrese el sueldo por hora: "))
    
    sueldo_base = horas_trabajadas * sueldo_por_hora
    if horas_trabajadas == 10:
        porcentaje_aumento = 0.20  
    elif horas_trabajadas == 15:
        porcentaje_aumento = 0.30  
    elif horas_trabajadas == 20:
        porcentaje_aumento = 0.15  
    elif horas_trabajadas > 25:
        porcentaje_aumento = 0.08  
    else:
        porcentaje_aumento = 0.00  
        
    monto_aumento = sueldo_base * porcentaje_aumento
    sueldo_neto = sueldo_base + monto_aumento
    
    print(f"\n--- Resultados para {nombre}")
    print(f"Sueldo Base: ${sueldo_base}")
    print(f"Aumento a pagar ({int(porcentaje_aumento * 100)}%): ${monto_aumento}")
    print(f"Sueldo Neto cobrado: ${sueldo_neto}")
    
   
    total_trabajadores += 1
    monto_total_neto += sueldo_neto
    
    continuar = input("\n¿Desea ingresar otro trabajador? (si/no): ")

print("REPORTE FINAL ")
print(f"Total de trabajadores ingresados: {total_trabajadores}")
print(f"Monto total de sueldos netos pagados: ${monto_total_neto}")




##

