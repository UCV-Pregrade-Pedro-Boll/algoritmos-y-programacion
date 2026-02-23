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
								#de aqui en adelante dentro de la opcion numero 2 condicionamos que la variable tome su nombre en castellano a la hora de mostrarse en el resultado para las fechas de inicio y termino
								if a ==2000: 
									a = "dos mil"
								elif a ==2001:
									a = "dos mil uno"
								elif a ==2002:
									a = "dos mil dos"
								elif a ==2003:
									a = "dos mil tres"
								elif a ==2004:
									a = "dos mil cuatro"
								elif a ==2005:
									a = "dos mil cinco"
								elif a ==2006:
									a = "dos mil seis"
								elif a ==2007:
									a = "dos mil siete"
								elif a ==2008:
									a = "dos mil ocho"
								elif a ==2009:
									a = "dos mil nueve"
								if a2 ==2000: 
									a2 = "dos mil"
								elif a2 ==2001:
									a2 = "dos mil uno"
								elif a2 ==2002:
									a2 = "dos mil dos"
								elif a2 ==2003:
									a2 = "dos mil tres"
								elif a2 ==2004:
									a2 = "dos mil cuatro"
								elif a2 ==2005:
									a2 = "dos mil cinco"
								elif a2 ==2006:
									a2 = "dos mil seis"
								elif a2 ==2007:
									a2 = "dos mil siete"
								elif a2 ==2008:
									a2 = "dos mil ocho"
								elif a2 ==2009:
									a2 = "dos mil nueve"
								if m ==1:  
									m = "Enero"
								elif m ==2:
									m = "Febrero"
								elif m ==3:
									m = "Marzo"
								elif m ==4:
									m = "Abril"
								elif m ==5 :
									m = "Mayo"
								elif m ==6:
									m = "Junio"
								elif m ==7 :
									m = "Julio"
								elif m ==8:
									m = "Agosto"
								elif m ==9:
									m = "Septiembre"
								elif m ==10:
									m = "Octubre"
								elif m ==11:
									m = "Noviembre"
								elif m ==12 :
									m = "Diciembre"
								if m2 ==1:  
									m2 = "Enero"
								elif m2 ==2:
									m2 = "Febrero"
								elif m2 ==3:
									m2 = "Marzo"
								elif m2 ==4:
									m2 = "Abril"
								elif m2 ==5 :
									m2 = "Mayo"
								elif m2 ==6:
									m2 = "Junio"
								elif m2 ==7 :
									m2 = "Julio"
								elif m2 ==8:
									m2 = "Agosto"
								elif m2 ==9:
									m2 = "Septiembre"
								elif m2 ==10:
									m2 = "Octubre"
								elif m2 ==11:
									m2 = "Noviembre"
								elif m2 ==12 :
									m2 = "Diciembre"
								if d== 1:
									d= "primero"
								elif d ==2:
									d = "dos"
								elif d ==3:
									d = "tres"
								elif d ==4:
									d = "cuatro"
								elif d ==5:
									d = "cinco"
								elif d ==6:
									d = "seis"
								elif d ==7:
									d = "siete"
								elif d ==8:
									d = "ocho"
								elif d ==9:
									d = "nueve"
								elif d ==10:
									d = "diez"
								elif d ==11:
									d = "once"
								elif d ==12:
									d = "doce"
								elif d ==13:
									d = "trece"
								elif d ==14:
									d = "catorce"
								elif d ==15:
									d = "quince"
								elif d == 21:
									d="veintiuno"
								elif d ==30:
									d="treinta"
								elif d ==31:
									d="treinta y uno"
								if (d>=16 and d<30):
									uni = d%10
								if uni == 1 :
									ds =str("uno")
								elif uni == 2:
									ds = str("dos")
								elif uni == 3:
									ds = str("tres")
								elif uni == 4:
									ds = str("cuatro")
								elif uni == 5:
									ds = str("cinco")
								elif uni == 6:
									ds = str("seis")
								elif uni == 7:
									ds = str("siete")
								elif uni == 8:
									ds = str("ocho")
								elif uni == 9:
									ds = str("nueve")
								if d>=16 and d<20:
									d= "dieci"+str(ds)
								if d>21 and d<30:
									d= "veinti"+str(ds)
								if d2==1:	
									d2 ="primero"
								elif d2 ==2:
									d2 = "dos"
								elif d2 ==3:
									d2 = "tres"
								elif d2 ==4:
									d2 = "cuatro"
								elif d2 ==5:
									d2 = "cinco"
								elif d2 ==6:
									d2 = "seis"
								elif d2 ==7:
									d2 = "siete"
								elif d2 ==8:
									d2 = "ocho"
								elif d2 ==9:
									d2 = "nueve"
								elif d2 ==10:
									d2 = "diez"
								elif d2 ==11:
									d2 = "once"
								elif d2 ==12:
									d2 = "doce"
								elif d2 ==13:
									d2 = "trece"
								elif d2 ==14:
									d2 = "catorce"
								elif d2 ==15:
									d2 = "quince"
								elif d2 == 21:
									d2="veintiuno"
								elif d2 ==30:
									d2="treinta"
								elif d2 ==31:
									d2="treinta y uno"
								if (d2>=16 and d2<30):
									uni2 = d2%10
								if uni2 == 1 :
									ds2 =str("uno")
								elif uni2 == 2:
									ds2 = str("dos")
								elif uni2 == 3:
									ds2 = str("tres")
								elif uni2 == 4:
									ds2 = str("cuatro")
								elif uni2 == 5:
									ds2 = str("cinco")
								elif uni2 == 6:
									ds2 = str("seis")
								elif uni2 == 7:
									ds2 = str("siete")
								elif uni2 == 8:
									ds2 = str("ocho")
								elif uni2 == 9:
									ds2 = str("nueve")
								if d2>=16 and d2<20:
									d2= "dieci"+str(ds2)
								if d2>21 and d2<30:
									d2= "veinti"+str(ds2)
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