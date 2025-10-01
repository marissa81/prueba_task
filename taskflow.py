# taskflow.py

# Abstracción
class Tarea:
    def __init__(self, titulo, descripcion):
        self.titulo = titulo
        self.descripcion = descripcion
        self.completada = False

    # Encapsulamiento
    def marcar_completada(self):
        self.completada = True

    def mostrar_info(self):
        estado = "Completada ✅" if self.completada else "Pendiente ⏳"
        return f"[{estado}] {self.titulo}: {self.descripcion}"


# Herencia y polimorfismo
class TareaPrioritaria(Tarea):
    def __init__(self, titulo, descripcion, prioridad):
        super().__init__(titulo, descripcion)
        self.prioridad = prioridad

    def mostrar_info(self):
        estado = "Completada ✅" if self.completada else "Pendiente ⏳"
        return f"[{estado}] {self.titulo} (Prioridad: {self.prioridad}) - {self.descripcion}"


# Gestor de tareas (modularidad)
class GestorTareas:
    def __init__(self):
        self.tareas = []

    def agregar_tarea(self, tarea):
        self.tareas.append(tarea)

    def mostrar_todas(self):
        for tarea in self.tareas:
            print(tarea.mostrar_info())

    # Dentro de class GestorTareas en taskflow.py
def eliminar_tarea(self, titulo):
    for tarea in self.tareas:
        if tarea.titulo == titulo:
            self.tareas.remove(tarea)
            return True
    return False



# Ejemplo de uso
if __name__ == "__main__":
    gestor = GestorTareas()

    tarea1 = Tarea("Comprar pan", "Ir a la panadería")
    tarea2 = Tarea("Estudiar ISW", "Preparar exposición")
    tarea3 = TareaPrioritaria("Proyecto", "Avanzar en TaskFlow", "Alta")

    gestor.agregar_tarea(tarea1)
    gestor.agregar_tarea(tarea2)
    gestor.agregar_tarea(tarea3)

    tarea1.marcar_completada()

    gestor.mostrar_todas()
