saldo = 1000
print("Bienvenido ¿Que operacion desea realizar?")

print("1.Consultar Saldo") 
print("2.Retirar Dinero")
print("3.depositar Dinero")

operacion = int(input("Indique la operacion a realizar (1, 2, o 3): "))
if operacion == 1:
    print("Su saldo disponible es: ", saldo)

if operacion == 2:
   retirar = int(input("Cuanto diero desea Retirar?: "))

   if retirar > saldo:
       print("Fondos Insuficientes")

   if retirar <= saldo:
       retiro = saldo - retirar
       print("Usted ha retirado: ", retiro)
