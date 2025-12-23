print('*** Generador de Email ***')

nombre_usuario = 'Ubaldo Acosta Soto'
nombre_usuario_normalizado = nombre_usuario.replace(' ','.')
nombre_empresa = 'Global Mentoring'
extension_dominio = '.com.mx'
dominio_email_normalizado = f'{nombre_empresa.lower().replace(' ','')}{extension_dominio}'

email_final = f'{nombre_usuario_normalizado}@{dominio_email_normalizado}'

print('Nombre de Usuario:',nombre_usuario)
print('Nombre de Usuario Normalizado:',nombre_usuario_normalizado)

print('Nombre empresa:',nombre_empresa)
print('Extensión del dominio:',extension_dominio)
print('Dominio del email normalizado:',dominio_email_normalizado)


print('Email final generado:', email_final)


