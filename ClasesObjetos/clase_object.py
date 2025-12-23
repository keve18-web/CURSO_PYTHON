class Persona:
    def __init__(self, nombre, apellido):
      self.nombre = nombre
      self.apellido = apellido

  # Sobreescribir el metodo __str__
    def __str__(self):
      return f'''Persona:
nombre = {self.nombre}
apellido = {self.apellido}'''

#   Codigo Principal
persona = Persona('Kevin','Yataco')
print(persona) # El metodo __str__ se llama automaticamente desde el print