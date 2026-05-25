dinero_base = 150000
egreso = 0
deposito = 0

egreso_total = 0
deposito_total = 0

print('####-MENU-####')

print('1. Revisar saldo actual de la caja.')
print('2. Registrar egreso (Gasto de insumos).')
print('3. Registrar ingreso (Reposición de fondos).')
print('4. Ver balance neto de movimientos.')
print('5. Cerrar caja y salir.')






try:
 opcion = int(input('Ingrese su opcion: '))

 if opcion == 1:
    print(f'El saldo actual de la caja es: {dinero_base}')

 elif opcion == 2:
    egreso = int(input('Ingrese el monto del gasto: '))
    if egreso <= 0:
        print('Cantidad invalida, intente nuevamente')

    elif egreso > 150000:
       print('Cantidad supera el saldo disponible.')

    else:
     dinero_base -= egreso

     print(f'Gastos realizados, el saldo actual es: {dinero_base}')

     egreso_total += 1

 elif opcion == 3:
   deposito = int(input('Ingrese el monto del deposito: '))
   if deposito <= 0:
      print('Cantidad invalida, intente nuevamente.')

   elif deposito > 500000:
      print('Deposito supera la cantidad maxima para caja chica. ')
      
   else:
    dinero_base += deposito
    print(f'Deposito realizado, saldo actual es: {dinero_base}')

    deposito_total += 1



 elif opcion == 4:
   print(f'La cantidad de egresos ha sido {egreso_total} y la de depositos ha sido {deposito_total}')

 elif opcion == 5:
   print('Gracias por utilizar nuestro software, hasta la próxima.')

except ValueError:
 print('¡ERROR! valor invalido, intente nuevamente.')


