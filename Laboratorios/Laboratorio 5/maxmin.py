def MaxMin(A):
	n=0
	max=A[n]
	min=A[n]
	cont=1
	cont2=1
	n=n+1
	while(n<10):
		if(A[n]>max):
			max=A[n]
			cont=1
		else:
			if(A[n]==max):
				cont=cont+1
			if(A[n]<min):
				min=A[n]
				cont2=1
			else:
				if(A[n]==min):
					cont2=cont2+1
		n=n+1
	print ("El Resulto es, Maximo: "+str(max)+" esta "+str(cont)+" veces. Minimo: "+str(min)+" esta "+str(cont2)+" veces.")
n=0
A=[]
while(n<10):
	try:
		aux = int(raw_input("Ingrese un numero: "))
	except ValueError:
		print("Error en Valor")
	A.insert(n,aux)
	n=n+1
MaxMin(A)
	
			
			
			
			