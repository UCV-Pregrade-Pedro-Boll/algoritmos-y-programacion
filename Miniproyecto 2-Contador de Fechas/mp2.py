print "\n****************************************\nUCV. Facultad de Ciencias\nEscuela de Computacion\nAlgoritmos y Programacion\nMini-proyecto 2. Cuanto tiempo?\n****************************************\n\nMenu principal:\n\n  1. Desarrolladores\n  2. Determinacion de tiempo\n  3. Salir\n"
op= chr#declaramos la variable op como un caracter
uni=int#decalramos a la variable uni como un entero
uni2= int#declaramos a la variable uni2 como entero 
try:
	op = int(raw_input ("Por favor, indique su opcion: "))#pedimos al usuario que nos diga la opcion a trabajar dentro de la aplicacion
	print "\n****************************************\n"
except ValueError:
	print "El valor ingresado no es un numero "
if op == 1 or (op == 2) or (op == 3):
	if op == 2:#operacion para determinar cuanto ha transcurrido entre una fecha de entrada inicio y una fecha final de termino
		f1 = str(raw_input( "Introduzca la primera fecha con su hora ejemplo: 01/01/2000 00:00:01 :\n"))#pedimos al usuario que nos de la primera fecha (de inicio) para el calculo
		f2 = str(raw_input( "Introduzca la segunda fecha con el mismo formato de la fecha anterior:  \n"))#pedimos al usuario la segunda fecha (de termino) para calcular
		try:
			d = int(f1[0:2])#Capturamos los valores que seran del dia y los transformamos en numero de la primera fecha
			m = int(f1[3:5])#Capturamos los valores que seran del mes y los transformamos en  numero de la primera fecha
			a = int(f1[6:11])#Capturamos los valores que seran del an-o y los transformamos en numero de la primera fecha 
			h = int(f1[11:13])#Capturamos los valores que seran del hora y los transformamos en numero de la primera fecha
			mn = int(f1[14:16])#Capturamos los valores que seran del minutos y los transformamos en numero de la primera fecha
			s = int(f1[17:29])#Capturamos los valores que seran del segundos y los transformamos en numero de la primera fecha
			d2 = int(f2[0:2])#Capturamos los valores que seran del dia y los transformamos en numero de la segunda fecha
			m2 = int(f2[3:5])#Capturamos los valores que seran del mes y los transformamos en numero de la segunda fecha
			a2 = int(f2[6:11])#Capturamos los valores que seran del an-o y los transformamos en numero de la segunda fecha
			h2 = int(f2[11:13])#Capturamos los valores que seran del hora y los transformamos en numero de la segunda fecha
			mn2 = int(f2[14:16])#Capturamos los valores que seran del minutos y los transformamos en numero de la segunda fecha
			s2 = int(f2[17:29])#Capturamos los valores que seran del segundos y los transformamos en numero de la segunda fecha
		except Exception, e:
			print "Error en datos ingresados"
		ci= f1[2]#Capturamos los separadores usados
		cii= f1[5]#Capturamos los separadores usados
		pi= f1[13]#Capturamos los separadores usados
		pii= f1[16]#Capturamos los separadores usados
		c1 = f2[2]#Capturamos los separadores usados
		c2= f2[5]#Capturamos los separadores usados
		p1= f2[13]#Capturamos los separadores usados
		p2= f2[16]#Capturamos los separadores usados
		if ci== "/" and cii== "/" and pi== ":" and pii== ":" and c1== "/" and c2== "/" and p1== ":" and p2==":":#condiconamos que si alguno de los separadores ingresados no es el correspondiente el 
			f1s = (a * 31104000)+(m * 2592000)+(d * 86400)+(h * 3600)+(mn * 60)+s #pasamos toda la primera fecha a un valor en segundos para calcular su diferencia con respecto a la segunda
			f2s = (a2 * 31104000)+(m2 * 2592000)+(d2 * 86400)+(h2 * 3600)+(mn2 * 60)+s2#pasamos toda la segunda fecha a un valor en segundos para calcular su diferencia con respecto a la primera
			if (m==2 and d==29 and a==2001) or (m==2 and d==29 and a==2002) or (m==2 and d==29 and a==2003) or (m==2 and d==29 and a==2005) or (m==2 and d==29 and a==2006) or (m==2 and d==29 and a==2007) or (m==2 and d==29 and a==2009) or (m2==2 and d2==29 and a2==2001) or (m2==2 and d2==29 and a2==2002) or (m2==2 and d2==29 and a2==2003) or (m2==2 and d2==29 and a2==2005) or (m2==2 and d2==29 and a2==2006) or (m2==2 and d2==29 and a2==2007) or (m2==2 and d2==29 and a2==2009):#concidicionamos que febrero sea biciesto y tenga 28 dias
				print "\nError: Uno o ninguno de los a"+(chr(164))+"os es biciesto en tal caso Febrero solo posee 28 dias"
			else:
				if (m==2 and d>=30) or (m2==2 and d2>=30):#condicionamos el error de cuando en el mes de febrero se ingrese 30 o mas dias
					print "Error: Febrero no puede tener mas de 30 dias"
				else:
					if (d==31 and m==2) or (d==31 and m==4) or (d==31 and m==6 )or (d==31 and m==9) or (d==31 and m==11 ) or (d2==31 and m2==2) or (d2==31 and m2==4) or (d2==31 and m2==6 )or (d2==31 and m2==9) or (d2==31 and m2==11 ):#condicionamos los meses de 30  dias
						print "Error: Alguno de los meses no posee mas de 30 dias"
					else :
						if f1s>f2s:#Condicion para que solo ocurra la operacion cuando la primera fecha sea menor a la segunda
							print "\nError: la segunda fecha debe ser mayor a la primera"
						else:
							if (d < 1 or d > 31) or (m < 1 or m > 12) or (a< 2000 or a > 2009) or (h < 0 or h > 23) or (mn < 0 or mn > 59) or (s < 0 or s > 59) or (d2 < 1 or d2 > 31) or (m2 < 1 or m2 > 12) or (a2 < 2000 or a2 > 2009) or (h2 < 0 or h2 > 23) or (mn2 < 0 or mn2 > 59) or (s2 < 0 or s2 >59): #condicional para establecer el intervalo correcto de fechas
								print "Error: alguna de los valores ingresados en las fechas no es valido"
							else :
								ts = f2s-f1s#resta de las dos fechas para operar
								A= ts / 31104000#operacion para determinar los an-os
								x= ts % 31104000 
								M= x / 2592000#operacion para determinar los meses
								x= x % 2592000
								D= x / 86400#operacion para determinar los dias
								x= x % 86400
								H= x / 3600#operacion para determinar las horas
								x= x % 3600
								MN= x / 60#operacion para determinar los minutos 
								S= x % 60#operacion para determinar los segundos
								print "\nDel" ,d, "de" ,m, "del" " " "a"+(chr(164))+"o" ,a, "al" ,d2, "de" ,m2, "del" " " "a"+(chr(164))+"o" ,a2, "han transcurrido:\n" ,int(A),  "A"+(chr(164))+"o(s)" ,int(M), "mes(es)" ,int(D), "dia(s)" ,int(H), "hora(s)" ,int(MN), "minuto(s)" ,int(S), "segundo(s)\n\n****************************************"
		else:				
			print "Error: ha ingresado un separador incorrecto"
	if op == 3 :#operacion para salir de la aplicacion
		print "Opcion 3 - salir\n\ngracias por usar esta aplicacion\n\nHasta luego\n\n****************************************"
	if op == 1 :#operacion para creditos de desarrolladores 
		print "Opcion 1 - Desarrolladores\n\n     Jhonatan Gonzalez\n     C.I.: 20.026.641\n     Seccion C3\n\n     Pedro Boll\n     C.I.: 20.173.376\n     Seccion C3\n\nGracias por usar esta apliacion\n\n****************************************"
else:
	print "La opcion no es valida, las opciones validas son 1,2, o 3"
raw_input("Presione enter para salir")