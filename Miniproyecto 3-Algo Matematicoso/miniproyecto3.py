e= "true" # Inicializamos el valor de entrada del ciclo principal 
nr=0
accr=""
resp=""
res1=""
res2=""
op2=""
while e== "true" : # Ciclo pirncipal del programa
	print "\n****************************************\nUCV. Facultad de Ciencias\nEscuela de Computacion\nAlgoritmos y Programacion\nMini-Proyecto3. Algo Matematicoso\n****************************************\n\nMenu principal:\n\n  1. Desarrolladores\n  2. Operaciones entre Conjuntos\n  3. Salir\n"
	op= chr
	uni=int
	uni2= int
	try:
		op = int(raw_input ("Por favor, indique su opcion: ")) # Pedimos al usuario que suministe la opcion con que desea continuar dentro de la aplicaccion 
		print "\n****************************************\n"
	except ValueError:
		print "Error: el valor ingresado no es un numero "
	if op == 1 or op == 2 : # Concidional para la elegir cual opcion continuara el programa
		if op == 2: # Condicional que hara que el programa  opere los conjuntos 
			nr=nr+1
			dato = raw_input("Opcion 2-  Operaciones con Conjuntos\n\nSuministre los conjuntos a trabajar. Ejemplo: A={0,2,4,6,8,9} B={1,2,3} : \n\n")	# Pedimos al usuario la cadena de conjuntos
			cmplt = len(dato) # Usamos la herramienta len para conocer la longitudgitud de caracteres de la variable dato
			if(cmplt>=11):
				pn=2 # Inicializamos la variable pn en 2 para luego usarla como contador
				x="" 
				while x !=" ": 
					pn = pn + 1
					if pn==cmplt:
						pn = -1
					x = dato[pn]
				l1 = (dato[0])   
				i1 = (dato[1])	
				ll1 = (dato[2])	
				ll2 = (dato[(pn-1)])		
				l2 = (dato[(pn+1)])	
				i2 = (dato[(pn+2)])		
				ll3 = (dato[(pn+3)])		
				ll4 = (dato[cmplt-1])
				a = dato[3:pn-1]
				b = dato[pn+4:cmplt-1]
				m=0 # Inicializamos la variable en 0
				l=0 # Inicializamos la variable en 0
				if pn<0 or ord(l1)<65 or ord(l2)<65 or ord(l1)>90 or ord(l2)>90 or ord(ll1)!=123 or ord(ll3)!=123 or ord(ll2)!=125 or ord(ll4)!=125 or ord(i1)!=61 or ord(i2)!=61: #condiconal para evaluarr los rangos de elementos alfanumericos dentro de los conjuntos
					print "\n****************************************\n\nError, formato incorrecto debe ingresar los datos de la siguiente forma\nA={0,2,4,6,8,9} B={1,2,3}\n" # Si se presenta algun carater fuera de rango lanzara este error
					nr=nr-1
				else :
					la= len(a) # Medimos y capturamos la cantidad de caracteres en el primer conjunto
					lb= len(b) # Medimos y capturamos la cantidad de caracteres en el segundo conjunto
					pn2=0 # Inicializamos la variable en 0
					d=0 # Inicializamos la variable en 0
					iguales=""
					dif=""
					ig=""
					cont=0 # Inicializamos la variable en 0
					m=0 # Inicializamos la variable en 0
					conti=1 # Inicializamos la variable en 1
					close=""
					while(cont<len(a)): # Comparamos elemento por elemento cada cadena para poder arrojar un resultado
						elemento=a[cont]
						cont2=0
						ElementoIgual=0
						while(cont2<len(b)):
							elemento2=b[cont2]
							if(elemento==elemento2):
								ig=ig+elemento+","# Preparamos la variable para usarla en la union
								ElementoIgual=1
								break
							cont2=cont2+2
						if(ElementoIgual==0):
							dif=dif+elemento+"," # Preparamos la variable para usarla en la  interseccion
						cont=cont+2
					dif2=""
					ig2=""
					cont=0
					close=0
					while(cont<len(b)):
						elemento1=b[cont]
						cont2=0
						ElementoIgual1=0
						while(cont2<len(a)):
							elemento2i=a[cont2]
							if(elemento1==elemento2i):
								ElementoIgual1=1
								break
							cont2=cont2+2
						if(ElementoIgual1==0):
							dif2=dif2+elemento1+","  # Preparamos la variable para usarla en la  diferencia 
						cont=cont+2
						ig1=ig[0:len(ig)-1]
						dif1i=dif[0:len(dif)-1]
						dif2i=dif2[0:len(dif2)-1]
						uni= str(ig1)+","+str(dif1i)+","+str(dif2i) #Resultado de la union
						uni = uni[0:len(uni)-1]
					cont=0
					cont2=0
					while cont<len(a):
						argu=a[cont]
						cont=cont+2
						cont2=cont
						while cont2<len(a):
							argu2=a[cont2]
							cont2=cont2+2
							if argu==argu2: #Error al momento de conseguir dos elementos iguales en el primer conjunto 
								print "\n****************************************\n\nDentro de los conjuntos no debe haber elementos semejantes\n\n****************************************\n\n"
								close=1
								conti=2
								nr=nr-1
								break
						if close==1:
							break
					cont3=0
					cont4=0
					while cont3<len(b):
						argu3=b[cont3]
						cont3=cont3+2
						cont4=cont3
						while cont4<len(b):
							argu4=b[cont4]
							cont4=cont4+2
							if argu3==argu4: #Error al momento de conseguir dos elementos iguales en el segundo conjunto 
								print "\n****************************************\n\nDentro de los conjuntos no debe haber elementos semejantes\n\n****************************************\n\n"
								close=1
								conti=2
								nr=nr-1
								break
						if close==1:
							break
						while(m<la):
							m1=a[m]
							m=m+2
							if (ord(m1)>=65 and ord(m1)<=96) or ord(m1)==32 or ord(m1)==44: # Condicionamos el rango del error de los caracteres ingrresados
								print "\n****************************************\n\nError las letras deben estar en minuscula y no pueden haber espacios\nen los datos del conjunto y estos deben ser de forma a,1,c\n\n****************************************\n\n"  # Mostramos el error si la condicion se cumple
								conti=2
								nr=nr-1
								close=1
								break
						if close==1:
							break
						l=0
						while(l<lb):
							l1=b[l]
							l=l+2
							if (ord(l1)>=65 and ord(l1)<=96) or ord(l1)==32 or ord(l1)==44: # Condicionamos el rango del error de los caracteres ingrresados
								print "\n****************************************\n\nError las letras deben estar en minuscula y no pueden haber espacios\nen los datos del conjunto y estos deben ser de forma a,1,c\n\n****************************************\n\n"  # Mostramos el error si la condicion se cumple
								conti=2
								nr=nr-1
								close=1
								break
						if close==1:
							break
						conti=1
					while conti==1 :
						print "\n****************************************\n\nEscoja la operacion a realizar:\n	1.Union\n	2.Interseccion\n	3.Diferencia\n"
						try:
							op2= int(raw_input ("Por favor, indique su opcion: ")) # Pedimos al usario que operacion realizaremos con los conjuntos

							print "\n****************************************\n"
						except ValueError:
							print "Error el valor ingresado no es un numero "
							nr=nr-1
							break
						if op2<>1 and op2<> 2 and op2<>3 :
							print "Error. Opciones validas solo 1,2 y 3" # Lanzamos error si el usuario no coloca una opcion valida
						else : # Seleccion para determinar segun la opcion ingresada que instrucciones relizara
							if op2==1 :#Opcion de resultado de la union de los conjuntos
								accr= str(accr)+" Union,"
								resp= "AUB : {"+uni+"}"
								conti=2
								print "Opcion 2.1 - Union \n"
								print "El resultado de AUB es igual a: {"+uni+"}\n\n****************************************"
							elif op2==2 :  # Opcion de resultado de la interseccion de los conjuntos
								accr= str(accr)+" Interseccion,"
								resp= "AnB : {"+ig1+"}"
								conti=2
								print "Opcion 2.2 - Interseccion \n"
								print "El resultado de AnB es igual a: {"+ig1+"}\n\n****************************************"
							else :# Opcion de resultado de la diferencia de los conjuntos
								accr= str(accr)+" Diferencia,"
								resp= "La diferencia entre A-B : {"+dif1i+"}\nLa diferencia entre B-A : {"+dif2i+"}"
								conti=2
								print "Opcion 2.3 - Diferencia \n" 
								print "El resultado de la diferencia entre A-B es igual a: {"+dif1i+"}\n \nEl resultado de la diferencia entre B-A es igual a: {"+dif2i+"}\n\n****************************************"
			else:
				print "Error al ingresar datos no se puede procesar el conjunto"  # Error si los conjuntos colocados no son validos
		while nr==1 :
			res1=resp
			break
		res2=resp
		exit=1
		if op == 1 :# Opcion para ver los creditos de los desarrolladoes de esta aplicacion
			print "Opcion 1 - Desarrolladores\n\n     Jhonatan Gonzalez\n     C.I.: 20.026.641\n     Seccion C3\n\n     Pedro Boll\n     C.I.: 20.173.376\n     Seccion C3\n\nGracias por usar esta apliacion\n\n****************************************"
		while exit==1 or conti==2 or close==1: # Ciclo que nos determina si volvemos al menu principal o salimos de esta aplicacion
			print ""
			salida = raw_input ("Volver al Menu principal (Mp), Salir(S): ")
			print "\n****************************************\n\n"
			exit ==2
			if salida == "s" or salida == "S": # Determinamos la salida de la aplicacion
				e="false"
				accr1=accr[1:len(accr)-1]
				if nr==0 :
					accr1= "no se realizo ninguna accion"
					res1= "no se realizo ningun conjunto"
					res2= "no se realizo ningun conjunto"
				print "Opcion 3- Salir del Programa\n"
				print "Cantidad de pares conjuntos utilizados:\n",nr,"\n\nOperaciones realizadas:\n",accr1,"\n\nPrimer conjunto creado:\n",res1,"\n\nUltimo conjunto creado:\n",res2,"\n"
				print "Gracias por usar este programa!\n\n****************************************\n"
				fn=raw_input ("Presione cualquier tecla para salir")
				break
			elif salida == "Mp" or salida == "MP" or salida == "mp" or salida == "mP" : # Determinamos el retorno al menu principal 
				e="true"
				break
			else :
				print "Error no es una opcion valida opciones validas solo Mp o S\n " " " 
				exit = 1
	elif op == 3 or e=="3": #Opcion que nos determina la salida a la aplicacion
		accr1=accr[1:len(accr)-1]
		if nr==0:
			accr1= "no se realizo ninguna accion"
			res1= "no se realizo ningun conjunto"
			res2= "no se realizo ningun conjunto"
		print "Opcion 3- Salir del Programa\n"
		print "Cantidad de pares conjuntos utilizados:\n",nr,"\n\nOperaciones realizadas:\n",accr1,"\n\nPrimer conjunto creado:\n",res1,"\n\nUltimo conjunto creado:\n",res2,"\n"
		print "Gracias por usar este programa!\n\n****************************************\n"
		fn=raw_input ("Presione cualquier tecla para salir")
		e="false"
	else:
		print "Error la opcion no es valida, las opciones validas son 1,2, o 3" # Lanzamos error al usuario si este coloca una opcion invalida para el menu principal