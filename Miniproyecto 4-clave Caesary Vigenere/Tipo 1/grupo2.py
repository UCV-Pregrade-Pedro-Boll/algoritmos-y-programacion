def DecodificarCaesar(cadena,k):
	c=0 ; cod=""	
	while c<len(cadena) :
		carac_pos= ord(cadena[c])
		if k>25 or k<0:
			k=k%26
		if carac_pos>=65 and  carac_pos<=90 :
			carac_pos=carac_pos-k
			if carac_pos>90:
				carac_pos=carac_pos-26
			elif carac_pos<65:
				carac_pos=carac_pos+26
		elif carac_pos>=97 and  carac_pos<=122:
			carac_pos=carac_pos-k
			if carac_pos>122:
				carac_pos=carac_pos-26
			elif carac_pos<97:
				carac_pos=carac_pos+26
		carac_pos=chr(carac_pos)
		cod=cod+carac_pos
		c=c+1
	return cod
def CodificarVigenere(cadena,clave):
	c=0 ; cod=""; x = 0
	while c<len(cadena) :
		carac_pos= ord(cadena[c])
		clav= ord(clave[x])
		if (clav>=97 and clav<=122) :
			clav=clav-97
		elif (clav>=65 and clav<=90) :
			clav=clav-65
		if (carac_pos>=65 and carac_pos<=90) :
			carac_pos=(((carac_pos-65)+clav)%26)+65
		elif (carac_pos>=97 and carac_pos<=122) :
			carac_pos=(((carac_pos-97)+clav)%26)+97
		carac_posi=chr(carac_pos)
		cod=cod+carac_posi
		c=c+1
		x = x + 1
		if x >= len(clave):
			x = 0
	return cod
def MostrarIntegrantes():
	print (" \n     	  Jhonatan Gonzalez\n     	  C.I.: 20.026.641\n     	  Seccion C3\n\n     	  Pedro Boll\n     	  C.I.: 20.173.376\n     	  Seccion C3\n\nGracias por usar esta apliacion\n\n****************************************")
