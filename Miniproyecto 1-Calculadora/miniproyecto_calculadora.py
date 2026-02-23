print
print "*************************************************"
print 
print "____________//CALCULADORA CIENTIFICA\____________"
print 
print "Miniproyecto 1 ------ Algortimos y programacion"
print "    Por: PEDRO BOLL y JHONATAN GONZALEZ"
print "_________________________________________________"
print 
print "_________________________________________________"
print 
print "BIENVENID@ A LA CALCULADORA CIENTIFICA"
print 
OP= chr
y= chr
x=chr
x = input("Por favor ingrese el valor numerico de X: ")
if type (1.0) == type (x) :# este comando nos permite condicionar que si el usuario coloca un valor real aparesca un mensaje de error
	print
	print ('ERROR: Por Favor, ingrese un valor numerico entero. X no puede poseer un valor real')
	
else:
    print 
    print "1)Para Sumar presione +"
    print "2)Para Restar presione -"
    print "3)Para Multiplicar presione *"
    print "4)Para Dividir presione /"
    print "5)Para Resto presione %" 
    print "6)Para Elevar use ^"
    print "7)Para Raiz Cuadrada use \ "
    print 
    OP = raw_input ('Que operacion desea realizar? ') 
    print
    if (OP == "+" or OP=="-" or OP=="*" or OP=="/" or OP=="%" or OP=="^" or OP==(chr(92))):
	 if OP==(chr(92)):# condiciona que al momento en que el usuario coloque el caracter "\" este indique al programa que debe realizar la raiz cuadrada del numero ingresado
		 if x >=0 :# este condicional se ejecuta para determinar las raizes que sean positivas que poseen una respuesta real
			r= x ** 0.5
			print
			print "La raiz cuadrada de X es: " 
			print 
			print r
		 else :# el procedimiento a continuacion nos sirve para determinar una raiz negativa de resultado imaginario
			r= (-1 * x)** 0.5 
			print 
			print "La raiz cuadrada de X es: " 
			print 
			print r,'i'
	 else :
	   y = input("Por favor ingrese el valor numerico de Y: ")
	   if type (1.0) == type (y) :
		print 
		print ('ERROR: Por Favor, ingrese un valor numerico entero. Y no puede poseer un valor real')
	   else:
		 if OP=="+" :# condiciona que al momento en que el usuario coloque el caracter "+" este indique al programa que debe sumar
		  r = x+y
		  print 
		  print "La suma de X y Y es: "
		  print 
		  print r
		 if OP=="-":# condiciona que al momento en que el usuario coloque el caracter "-" este indique al programa que debe restar
		  r = x-y
		  print 
		  print "la resta de X y Y es: "
		  print 
		  print  r
		 if OP=="*":# condiciona que al momento en que el usuario coloque el caracter "*" este indique al programa que debe multiplicar
		  r = x*y
		  print
		  print "La multiplicacion de X y Y es: "
		  print 
		  print  r 
		 if OP=="/":# condiciona que al momento en que el usuario coloque el caracter "/" este indique al programa que debe dividir
		  if(y==0):#esto nos sirve para evitar la division entre cero
		   print 
		   print "ERROR: La operacion no es valida"
		  else:
		   r = (x + 0.0) / (y + 0.0)#el codigo se realizo de tal manera que aunque los valores de entrada fueran numeros enteros el resultado pueda ser real
		   print 
		   print "La division de X entre Y es: "
		   print 
		   print r
		 if (OP == "%"):# condiciona que al momento en que el usuario coloque el caracter "%" este indique al programa que debe mostrar el resto de la division
			if(y==0):#ver comentario anterior sobre la division entre 0
				print 
				print "ERROR: La operacion no es valida"
			else:
				r = x % y
				print " "
				print "El resto de X y Y es: "
				print 
				print r
		 if OP== "^":
		    r= x**y
		    print r
    else:
	 print('El simbolo de la operacion no es un caracter valido')
print "_________________________________________________"
print " "
print "_________________________________________________"
print " "
print "GRACIAS POR USAR ESTA CALCULADORA. HASTA LUEGO!"
print " "
print "*************************************************"
raw_input( ) 