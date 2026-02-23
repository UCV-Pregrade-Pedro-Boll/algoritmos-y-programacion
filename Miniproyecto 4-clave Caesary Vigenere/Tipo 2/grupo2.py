def DecodificarCaesar(cadena,k):
	n=0
	result=""
	k=abs(k%26)
	while(n<len(cadena)):
		aux=ord(cadena[n])
		if(aux>64)and(aux<91):
			aux=aux-k
			while(aux<65):
				aux=aux+26
			while(aux>90):
				aux=aux-26
		elif(aux>96)and(aux<123):
			aux=aux-k
			while(aux<97):
				aux=aux+26
			while(aux>122):
				aux=aux-26
		result=result+chr(aux)
		n=n+1
	return result
def CodificarVigenere(cadena,clave):
	n=0
	n2=0
	result=""
	if len(clave) >len(cadena) :
		print "Error, el valor de n debe ser cadenaenor a la cantidad de caracteres que posea la frase ingresada"
		return "Error. No se pudo procesar la cadena"
	else:
		while(n<len(cadena)):
			aux=ord(cadena[n])
			aux2=ord(clave[n2])
			if((aux>64)and(aux<91))or((aux>96)and(aux<123)):
				if(aux2<91):
					aux2=aux2-65
				if(aux2>96):
					aux2=aux2-97
				if(aux<91):
					aux=aux-65
					aux=((aux+aux2)%26)+65
				elif(aux>96)and(aux<123):
					aux=aux-97
					aux=((aux+aux2)%26)+97
			result=result+chr(aux)
			n=n+1
			n2=n2+1
			if(n2==len(clave)):
				n2=0
		return result
def MostrarIntegrantes():
	print("\nDesarrollador(es)\n \n          Javier Antonio Flores Vera \n           C.I.:20595080 \n           Secci"+chr(162)+"n: C4 \n \n          Ricardo Jose Gonzalez \n           C.I.:20248874 \n           Secci"+chr(162)+"n: C4 ")
		