def CodificarCaesar(cadena,k):
	c=0 ; cod=""	
	while c<len(cadena) :
		carac_pos= ord(cadena[c]) # Se lee la posicion del orden ascii de la cadena 
		if k>25 or k<0:
			k=k%26 # Se obtiene el mod en numeros mayores al alfabeto y optener una clave valida
		if carac_pos>=65 and  carac_pos<=90 :
			carac_pos=carac_pos+k # Se suma la clave al caracter
			if carac_pos>90:
				carac_pos=carac_pos-26 # Se resta si el carcacter se pasa del rango del alfabeto
			elif carac_pos<65:
				carac_pos=carac_pos+26 # Se suma si el carcacter se pasa del rango del alfabeto
		elif carac_pos>=97 and  carac_pos<=122:
			carac_pos=carac_pos+k # Idem prosedimiento
			if carac_pos>122:
				carac_pos=carac_pos-26
			elif carac_pos<97:
				carac_pos=carac_pos+26
		carac_pos=chr(carac_pos) # Se transforma a caracter el resultado optenido
		cod=cod+carac_pos # Se concatena el resultado creando la cadena codificada
		c=c+1 # El contador se suma uno para la iteracion
	return cod
def DecodificarVigenere(cadena,clave):
	c=0 ; cod=""
	if len(clave) >len(cadena):
		print "Error, el valor de n debe ser cadena debe ser menor a la cantidad de caracteres que posea la frase ingresada"
		return "Error. No se pudo procesar la cadena"
	else:
		for i in range (0,len(cadena),1): 
			clave=clave+clave[i] # Se utiliza lo resultante para operar la cadena
		else:
			while c<len(cadena):
				carac_pos= ord(cadena[c]) # Se lee la posicion del orden ascii de la cadena 
				clav= ord(clave[c]) # De la misma manera se hace con clave
				if (clav>=97 and clav<=122):
					clav=clav-97 # Se retorna la resta del valor ascii para operacion
				elif (clav>=65 and clav<=90) :
					clav=clav-65 # Idem procedimiento anterior
				if (carac_pos>=65 and carac_pos<=90):
					carac_pos=(((carac_pos-65)-clav)%26)+65 # El caracter se obtiene operando la cadena codificada con la clave
				elif (carac_pos>=97 and carac_pos<=122):
					carac_pos=(((carac_pos-97)-clav)%26)+97 # Idem comentario anterior
				carac_posi=chr(carac_pos) # Se transforma a caracter el resultado
				cod=cod+carac_posi # Se concatena el resultado creando la cadena decodificada
				c=c+1 # El contador se suma uno para la iteracion
			return cod
def MostrarIntegrantes():
	print (" \n     	  Jhonatan Gonzalez\n     	  C.I.: 20.026.641\n     	  Seccion C3\n\n     	  Pedro Boll\n     	  C.I.: 20.173.376\n     	  Seccion C3\n\nGracias por usar esta apliacion\n\n****************************************")