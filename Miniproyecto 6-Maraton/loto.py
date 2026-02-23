ciclo=int(raw_input())
while(ciclo!=0):
  carton=(raw_input()).split(" ")
  for i in range(1,len(carton)):
    for j in range (0, len(carton)-i):
	if int(carton[j]) > int(carton[j+1]):
	  elemento=carton[j]
	  carton[j]=carton[j+1]
	  carton[j+1]=elemento
  cadena=""
  for cont in range(0,len(carton)):
    cadena=cadena+str(carton[cont])+" "
  cadena=cadena[0:(len(cadena)-1)]
  print cadena
  ciclo=int(raw_input())
  