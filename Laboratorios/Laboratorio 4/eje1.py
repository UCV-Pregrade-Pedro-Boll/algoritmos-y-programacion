import funiones
x = int(raw_input("Ingrese un numero: "))
if(x>=1):
	fac=funciones.factorial(x)
	i=1
	while(i<10):
		res= x+1
		div= x % 10
		if(div==0):
			error=1
			break
		else:
			res=res/div
			error=0
		i=i+1
	if(error==1):
		print "Error"
	else:
		print fac*res
else:
	print("Dato Invalido")