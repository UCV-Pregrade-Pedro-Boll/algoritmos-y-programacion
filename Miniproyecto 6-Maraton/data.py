dato="0"
while(dato=="0"):
	l1=raw_input("")
	l2=raw_input("")
	l1=l1.split(" ")
	l2=l2.split(" ")
	nombre=l1[0]
	edad=l1[1]
	apellido=l2[0]
	sexo=l2[1]
	print nombre,apellido,"= Sexo:",sexo,"Edad:",edad
	dato=raw_input()