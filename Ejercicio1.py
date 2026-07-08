planes = {
    'F001': {'nombre': 'Plan Básico', 'tipo': 'mensual', 'duracion': 1, 'acceso_piscina': True, 'incluye_clases': False, 'horario': 'mañana'},
    'F002': {'nombre': 'Plan Full', 'tipo': 'mensual', 'duracion': 1, 'acceso_piscina': True, 'incluye_clases': True, 'horario': 'todo el día'},
    'F003': {'nombre': 'Plan Anual Oro', 'tipo': 'anual', 'duracion': 12, 'acceso_piscina': True, 'incluye_clases': True, 'horario': 'todo el día'},
    'F004': {'nombre': 'Plan Trimestral', 'tipo': 'trimestral', 'duracion': 3, 'acceso_piscina': False, 'incluye_clases': True, 'horario': 'tarde'},
    'F005': {'nombre': 'Plan VIP', 'tipo': 'anual', 'duracion': 12, 'acceso_piscina': True, 'incluye_clases': True, 'horario': 'todo el día'},
    'F006': {'nombre': 'Plan Nocturno', 'tipo': 'mensual', 'duracion': 1, 'acceso_piscina': False, 'incluye_clases': False, 'horario': 'noche'}
}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15]
}

def cupos_tipo(tipo):
    tipo_buscado = tipo.lower()
    total_cupos = 0
    
    for codigo, datos in planes.items():
        if datos['tipo'].lower() == tipo_buscado:
            if codigo in inscripciones:
                total_cupos += inscripciones[codigo][1]
                
    print(f"El total de cupos disponibles es: {total_cupos}")

def busqueda_precio(p_min, p_max):
    resultados = []
    
    for codigo, datos_inscripcion in inscripciones.items():
        precio = datos_inscripcion[0]
        cupos = datos_inscripcion[1]
        
        if p_min <= precio <= p_max and cupos > 0:
            if codigo in planes:
                nombre_plan = planes[codigo]['nombre']
                resultados.append(f"{nombre_plan}--{codigo}")
    
    if resultados:
        resultados.sort()
        print(f"Los planes encontrados son: {resultados}")
    else:
        print("No hay planes en ese rango de precios.")

def actualizar_precio(codigo, nuevo_precio):
    codigo_up = codigo.upper()
    if codigo_up in inscripciones:
        inscripciones[codigo_up][0] = nuevo_precio
        return True
    return False

def validar_codigo(codigo):
    if not codigo or codigo.strip() == "":
        return False
    if codigo.upper() in planes or codigo.upper() in inscripciones:
        return False
    return True

def validar_nombre(nombre):
    return bool(nombre and nombre.strip())

def validar_tipo(tipo):
    return tipo in ['mensual', 'trimestral', 'anual']

def validar_duracion(duracion):
    return duracion > 0

def validar_acceso_piscina(opcion):
    return opcion in ['s', 'n']

def validar_incluye_clases(opcion):
    return opcion in ['s', 'n']

def validar_horario(horario):
    return bool(horario and horario.strip())

def validar_precio(precio):
    return precio > 0

def validar_cupos(cupos):
    return cupos >= 0

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
    codigo_up = codigo.upper()
    if codigo_up in planes or codigo_up in inscripciones:
        return False
    
    piscina_bool = True if acceso_piscina == 's' else False
    clases_bool = True if incluye_clases == 's' else False
    
    planes[codigo_up] = {
        'nombre': nombre,
        'tipo': tipo,
        'duracion': duracion,
        'acceso_piscina': piscina_bool,
        'incluye_clases': clases_bool,
        'horario': horario
    }
    inscripciones[codigo_up] = [precio, cupos]
    return True

def eliminar_plan(codigo):
    codigo_up = codigo.upper()
    if codigo_up in planes and codigo_up in inscripciones:
        del planes[codigo_up]
        del inscripciones[codigo_up]
        return True
    return False

def menu_principal():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("=====================================")
        
        opcion = input("Ingrese opción: ").strip()
        
        if opcion == '1':
            tipo = input("Ingrese tipo de plan a consultar: ")
            cupos_tipo(tipo)
            
        elif opcion == '2':
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        break
                    else:
                        print("Los precios deben ser mayores o iguales a cero y p_min <= p_max.")
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max)
            
        elif opcion == '3':
            while True:
                codigo = input("Ingrese código del plan: ")
                while True:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                        if nuevo_precio > 0:
                            break
                        print("El precio debe ser un entero positivo.")
                    except ValueError:
                        print("Debe ingresar un valor entero.")
                
                if actualizar_precio(codigo, nuevo_precio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                
                resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp == 'n':
                    break
                    
        elif opcion == '4':
            codigo = input("Ingrese código del plan: ")
            if not validar_codigo(codigo):
                print("Error: Código inválido o ya existente.")
                continue
                
            nombre = input("Ingrese nombre del plan: ")
            if not validar_nombre(nombre):
                print("Error: El nombre no puede estar vacío.")
                continue
                
            tipo = input("Ingrese tipo (mensual/trimestral/anual): ").strip().lower()
            if not validar_tipo(tipo):
                print("Error: Tipo debe ser 'mensual', 'trimestral' o 'anual'.")
                continue
                
            try:
                duracion = int(input("Ingrese duración (meses): "))
                if not validar_duracion(duracion):
                    print("Error: La duración debe ser mayor que cero.")
                    continue
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                continue
                
            acceso_piscina = input("¿Incluye acceso a piscina? (s/n): ").strip().lower()
            if not validar_acceso_piscina(acceso_piscina):
                print("Error: Debe ingresar 's' o 'n'.")
                continue
                
            incluye_clases = input("¿Incluye clases grupales? (s/n): ").strip().lower()
            if not validar_incluye_clases(incluye_clases):
                print("Error: Debe ingresar 's' o 'n'.")
                continue
                
            horario = input("Ingrese horario: ")
            if not validar_horario(horario):
                print("Error: El horario no puede estar vacío.")
                continue
                
            try:
                precio = int(input("Ingrese precio: "))
                if not validar_precio(precio):
                    print("Error: El precio debe ser mayor que cero.")
                    continue
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                continue
                
            try:
                cupos = int(input("Ingrese cupos: "))
                if not validar_cupos(cupos):
                    print("Error: Los cupos deben ser mayores o iguales a cero.")
                    continue
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                continue
            
            if agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
                print("Plan agregado")
            else:
                print("El código ya existe")
                
        elif opcion == '5':
            codigo = input("Ingrese código del plan que desea eliminar: ")
            if eliminar_plan(codigo):
                print("Plan eliminado")
            else:
                print("El código no existe")
                
        elif opcion == '6':
            print("Programa finalizado.")
            break
            
        else:
            print("Debe seleccionar una opción válida")

if __name__ == "__main__":
    menu_principal()