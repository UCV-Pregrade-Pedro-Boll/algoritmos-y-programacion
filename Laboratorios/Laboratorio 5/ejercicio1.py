impor ejercicio2
num=0
arre=[]
while num<10:
	try:
		num_ent=int(raw_input("suministre un numero entero: "))
	except ValueError:
		print "Ingrese un valor correcto, por favor"
	arre.append(num_ent)
	num=num+1
 MaxMin(arre)

def MaxMin(A):
	k=0
	maxi=A[k]
	mini=A[k]
	conta1=1
	conta2=1
	k=k+1
	while (k < 10):
		if (A[k]>maxi):
			maxi=A[k]
			cont=1
		else:
			if A[k]==maxi:
				conta1=conta1+1
			if A[k]<mini:
				mini=A[k]
				conta2=1
			else:
				if A[k]==mini:
					conta2=conta+1
		k=k+1
	print "El Resulto es, Maximo: "+str(maxi)+" esta "+str(conta1)+" veces. Minimo: "+str(mini)+" esta "+str(conta2)+" veces.
cadena=cad.ejericicio2
print cadena
