pequeño = 2500
mediano = 5000
grande = 10000

#Validacion de entrada: aceptar solo numeros positivos
while True:
    presupuesto = input('Digite su presupuesto:')

    # Verificar que todos los caracteres sean digitos 0-9
    es_numerico = True
    if presupuesto =='':
        es_numerico == False
    else: 
        for caracter in presupuesto:
            if caracter not in '0123456789':
                es_numerico = False
                break
    
    if not es_numerico:
        print('Por favor ingrese solo valores NUMERICOS enteros y positivos')
        continue

    presupuesto = int(presupuesto)
    break

if presupuesto > 0:
    if presupuesto >= grande:
        print('Preparando cafe grande')
        if presupuesto == grande:
            print('Gracias por su compra!')
        else:
            print('Su cambio es ', presupuesto - grande)
    elif presupuesto == mediano:
        print('Preparando cafe mediano')
        print('Gracias por su compra!')
    elif presupuesto >= pequeño:
        print('Preparando cafe pequeño')
        if presupuesto == pequeño:
            print('Gracias por su compra!')
        else:
            print('Su cambio es: ', presupuesto - pequeño)
    else:
        print('No te alcanza para ningun cafe')
else:
    print('El presupuesto debe ser mayor a 0')
