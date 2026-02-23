def contar(cad,car):
	posicion =0
	res=0
	while(posicion<>-1):
		posicion=cad.find(car)
		if(posicion<>-1):
			cad=cad[posicion+1:len(cad)]
			res=res+1
	return res
def contar2(cad,car):
	posicion=0
	res=0
	while(len(cad)>posicion):
		aux=cad[posicion]
		if(aux==car):
			res=res+1
		posicion=posicion+1
	return res
def insertar(cad,car,cant):
	posicion=0
	while(len(cad)>posicion):
		aux=cad[posicion]
		posicion=posicion+1
		if(aux==car):
			cad=cad[0:posicion]+(car*cant)+cad[posicion:len(cad)]
			posicion = posicion + cant
	return cad
cadena=raw_input("Ingrese cadena string: ")
car=raw_input("Ingrese caracter a buscar: ")
cant = contar2(cadena,car)
print insertar(cadena,car,cant)
