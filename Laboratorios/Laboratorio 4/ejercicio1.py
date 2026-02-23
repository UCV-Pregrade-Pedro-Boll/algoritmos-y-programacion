import fun
x = int(raw_input("Ingrese un numero para calcular: "))
if(x>0):
	resu1=fun.factorial(n)
	itera=1
	while(itera<10):
		res2= x+1
		di= x % 10
		if(di==0):
			error=1
			break
		else:
			res2=res2/di
			ciclo="falso"
		itera=itera+1
	if(ciclo=="true"):
		print "Error en el dato ingrasado "
	else:
		print fac*res
else:
	print("Dato Invalido")