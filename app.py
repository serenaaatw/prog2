# Crear una clase
class Profesor:
    # Atributos
    def __init__(self, nombre, materia, curso):
        self.nombre = nombre
        self.materia = materia
        self.curso = curso
    # Métodos
    def saludar(self):
        return print(f"Hola Developers, me llamo {self.nombre}")
    
profe_uno = Profesor("Pepe", "Programación", "Prog2")
profe_dos = Profesor("Ana", "Base de datos", "Prog3")

profe_uno.saludar()