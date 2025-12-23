print('*** Sistema para convertir Celcius a Farenheit - Viceversa ***')
def convert_celcius(f):
    cel = (f - 32) * 5/9
    return print(f'Resultado al convertir °F A °C = {cel}°')

def convert_farenheit(c):
    far = (c * 9/5) + 32
    return print(f'Resultado al convertir °C A °F = {far}°')

farenheit = float(input('°F = '))
convert_celcius(farenheit)

celcius = float(input('°C = '))
convert_farenheit(celcius)