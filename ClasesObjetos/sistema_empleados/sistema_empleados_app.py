from sistema_empleados.empleado import Empleado
from sistema_empleados.empresa import Empresa

print('*** SISTEMA DE EMPLEADOS ***')

# Crear una instancia de una empresa
empresa1 = Empresa('Global Mentoring')

# Contratar algunos empleados
empresa1.contratar_empleado('Kevin','Informatica')
empresa1.contratar_empleado('Violeta','Recursos Humanos')
empresa1.contratar_empleado('Pilar','Contabilidad')
empresa1.contratar_empleado('Fiorella','Archivos')
empresa1.contratar_empleado('Yordy','Informatica')

# Obtener el total de objetos de tipo empleado
print(f'Total de empleados: {Empleado.obtener_total_empleado()}')

# Obtener el numero de empleados en el departamento de ventas
print(f'Empleados en el departamento de informatica: '
      f'{empresa1.obtener_numero_empleado_departamento('Informatica')}')

# Mostrar todos los empleados de la empresa
empresa1.obtener_total_empleados()
