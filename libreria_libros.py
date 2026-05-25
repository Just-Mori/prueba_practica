libros : 100

retiro_total = 0
devolucion_total = 0




print('MENU')

print('1. Libros disponibles')
print('2. Retirar libros')
print('3. Devolver libros')
print('4. Historial de retiros y devoluciones')
print('5. Salir')

try:
 opcion = int(input('Ingrese su opcion: '))

 if opcion == 1:
    print(f'La cantidad de libros es: {libros}')

 elif opcion == 2:
    retirar = int(input('Ingrese la cantidad de libros a retirar: '))
    if retirar <= 0:
        print('Dato invalido, intente nuevamente.')

    elif retirar > libros:
        print('Retiro no puede superar el stock de libros disponibles. ')


    else:

     libros -= retirar
     print(f'Retiro realizado, cantidad actual de libros es: {libros}')


 elif opcion == 3:
   devolucion = int(input('Ingrese la cantidad de libros a retirar: '))
   if devolucion <= 0:
        print('Dato invalido, intente nuevamente.')

   elif devolucion > libros:
        print('Retiro no puede superar el stock de libros disponibles. ')


   else:

     libros += devolucion
     print(f'Retiro realizado, cantidad actual de libros es: {libros}')

 elif opcion == 4:
    print

 elif opcion == 5:
    print('Gracias por utilizar nuestro software, hasta la próxima.')

except ValueError:
 print('Dato invalido, intente nuevamente.')