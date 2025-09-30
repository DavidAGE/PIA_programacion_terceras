class Empleado:
    def __init__(self, nombre, departamento, fecha_ingreso, salario):
        self.nombre = nombre
        self.departamento = departamento
        self.fecha_ingreso = fecha_ingreso 
        self.salario = salario
        self.impuesto = salario * 0.1 if salario > 3000 else 0

    def mostrar_info(self):
        print(f"\nNombre: {self.nombre}")
        print(f"Departamento: {self.departamento}")
        print(f"Fecha ingreso: {self.fecha_ingreso}")
        print(f"Salario: {self.salario}")
        

    def ticket(self):
        print("\n--- TICKET EMPLEADO ---")
        print(f"Nombre: {self.nombre}")
        print(f"Departamento: {self.departamento}")
        print(f"Fecha ingreso: {self.fecha_ingreso}")
        print(f"Salario: {self.salario}")
        print(f"Impuesto: {self.impuesto:.2f}")
        print("-----------------------")


empleados = []

def añadir_empleado():
    nombre = input("Nombre del empleado: ").strip()
    departamento = input("Departamento: ").strip()
    fecha_ingreso = input("Fecha de ingreso (YYYY-MM-DD): ").strip()
    try:
        salario = float(input("Salario: "))
    except ValueError:
        print("Salario inválido.")
        return
    empleado = Empleado(nombre, departamento, fecha_ingreso, salario)
    empleados.append(empleado)
    print(f"Empleado {nombre} registrado correctamente.")

def mostrar_empleados():
    if empleados:
        for e in empleados:
            e.mostrar_info()
    else:
        print("No hay empleados registrados.")

def buscar_empleado(nombre):
    for e in empleados:
        if e.nombre.lower() == nombre.lower():
            return e
    return None

def modificar_empleado():
    nombre = input("Nombre del empleado a modificar: ").strip()
    e = buscar_empleado(nombre)
    if e:
        e.departamento = input(f"Nuevo departamento ({e.departamento}): ") or e.departamento
        e.fecha_ingreso = input(f"Nueva fecha de ingreso ({e.fecha_ingreso}): ") or e.fecha_ingreso
        try:
            salario = input(f"Nuevo salario ({e.salario}): ")
            if salario:
                e.salario = float(salario)
                e.impuesto = e.salario * 0.1 if e.salario > 3000 else 0
        except ValueError:
            print("Salario inválido. No se cambió.")
        print("Empleado modificado correctamente.")
    else:
        print("Empleado no encontrado.")

def eliminar_empleado():
    nombre = input("Nombre del empleado a eliminar: ").strip()
    e = buscar_empleado(nombre)
    if e:
        empleados.remove(e)
        print("Empleado eliminado.")
    else:
        print("Empleado no encontrado.")

def empleados_año_actual():
    año_actual = input("Ingresa el año actual : ").strip()
    encontrados = [e for e in empleados if e.fecha_ingreso.startswith(año_actual)]
    if encontrados:
        for e in encontrados:
            print(f"{e.nombre} - Fecha ingreso: {e.fecha_ingreso}")
    else:
        print("No hay empleados de ese año.")

def imprimir_ticket():
    nombre = input("Nombre del empleado: ").strip()
    e = buscar_empleado(nombre)
    if e:
        e.ticket()
    else:
        print("Empleado no encontrado.")


while True:
    print("\n- Menú Empleados -")
    print("1. Añadir empleado")
    print("2. Mostrar todos los empleados")
    print("3. Modificar empleado")
    print("4. Eliminar empleado")
    print("5. Empleados de un año específico")
    print("6. Imprimir ticket de empleado")
    print("7. Salir")
    
    opcion = input("Elige una opción: ").strip()
    
    if opcion == "1":
        añadir_empleado()
    elif opcion == "2":
        mostrar_empleados()
    elif opcion == "3":
        modificar_empleado()
    elif opcion == "4":
        eliminar_empleado()
    elif opcion == "5":
        empleados_año_actual()
    elif opcion == "6":
        imprimir_ticket()
    elif opcion == "7":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida.")
