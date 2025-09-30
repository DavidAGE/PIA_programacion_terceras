class Estudiante:
    def __init__(self, nombre, calificaciones):
        self.nombre = nombre
        self.calificaciones = calificaciones
        self.promedio = sum(calificaciones)/len(calificaciones)

    def mostrar_info(self):
        print(f"\nNombre: {self.nombre}")
        print("Calificaciones:", self.calificaciones)
        

    def actualizar_calificaciones(self, nuevas):
        self.calificaciones = nuevas
        self.promedio = sum(nuevas)/len(nuevas)
        print("Calificaciones actualizadas.")


estudiantes = []


def agregar_estudiante():
    nombre = input("Nombre del estudiante: ").strip()
    if any(e.nombre.lower() == nombre.lower() for e in estudiantes):
        print("Estudiante ya registrado.")
        return
    calificaciones = []
    for i in range(5):
        while True:
            try:
                cal = float(input(f"Calificación {i+1}: "))
                if 0 <= cal <= 100:
                    calificaciones.append(cal)
                    break
                else:
                    print("Calificación entre 0 y 100.")
            except ValueError:
                print("Número inválido.")
    estudiante = Estudiante(nombre, calificaciones)
    estudiantes.append(estudiante)
    print(f"Estudiante {nombre} agregado correctamente.")

def mostrar_estudiantes():
    if estudiantes:
        for e in estudiantes:
            e.mostrar_info()
    else:
        print("No hay estudiantes registrados.")

def buscar_estudiante(nombre):
    for e in estudiantes:
        if e.nombre.lower() == nombre.lower():
            return e
    return None

def modificar_calificaciones():
    nombre = input("Nombre del estudiante: ").strip()
    e = buscar_estudiante(nombre)
    if e:
        nuevas = []
        for i in range(5):
            while True:
                try:
                    cal = float(input(f"Nueva calificación {i+1}: "))
                    if 0 <= cal <= 100:
                        nuevas.append(cal)
                        break
                    else:
                        print("Calificación entre 0 y 100.")
                except ValueError:
                    print("Número inválido.")
        e.actualizar_calificaciones(nuevas)
    else:
        print("Estudiante no encontrado.")

def eliminar_estudiante():
    nombre = input("Nombre del estudiante a eliminar: ").strip()
    e = buscar_estudiante(nombre)
    if e:
        estudiantes.remove(e)
        print("Estudiante eliminado.")
    else:
        print("Estudiante no encontrado.")

def ver_promedio():
    nombre = input("Nombre del estudiante: ").strip()
    e = buscar_estudiante(nombre)
    if e:
        print(f"Promedio de {e.nombre}: {e.promedio:.2f}")
    else:
        print("Estudiante no encontrado.")


while True:
    print("\n--- Menú Calificaciones ---")
    print("1. Agregar estudiante")
    print("2. Mostrar todos los estudiantes")
    print("3. Modificar calificaciones")
    print("4. Eliminar estudiante")
    print("5. Ver promedio individual")
    print("6. Salir")
    
    opcion = input("Elige una opción: ").strip()
    
    if opcion == "1":
        agregar_estudiante()
    elif opcion == "2":
        mostrar_estudiantes()
    elif opcion == "3":
        modificar_calificaciones()
    elif opcion == "4":
        eliminar_estudiante()
    elif opcion == "5":
        ver_promedio()
    elif opcion == "6":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida.")
