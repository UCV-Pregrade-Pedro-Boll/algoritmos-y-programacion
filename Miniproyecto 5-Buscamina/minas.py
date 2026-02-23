import manejador
M=[]
archi=open("minas.in")
M=archi.readlines()
x=len(M)
for i in range(0,x):
	M[i]=M[i].split(" ")
	M[i].append(0)
y=len(M[0])
lix=[]
for i in range(0,y):
	lix.append(0)
M.append(lix)
x=len(M)
for i in range(0,x):
	aux=M[i][y-1]
	M[i][y-1]=M[0]
matriz=[]
matriz_logica=[]
matriz=manejador.crearmatriz(matriz,x,y)
M=manejador.contaminas(M,archi,x,y)
matriz_logica=manejador.crearmatlogica(matriz_logica,x,y)
valor=0
cont=0
l=manejador.contnum(M,x,y)
conta=l
while(valor!=3):
	manejador.imprimematriz(matriz,x,y)
	aux=1
	while aux:
		coordenada=raw_input(":")
		coordenadas2=coordenada.split(" ")
		conta=conta+1
		m2=manejador.espacios(M,x,y)
		tot=l+m2
		if conta==tot:
			valor=3 ; aux=0
			manejador.imprimematriz(M,x,y)
			print("Ganaste!")
			break
		elif (len(coordenadas2)==2):
			try:
				i=int(coordenadas2[0])
				j=int(coordenadas2[1])
				if i<x-1 and j<y-1:
					valor=manejador.coordenadas(i,j,M,matriz_logica,matriz,x,y)
					if valor==1 or valor==3:
						aux=0
			except ValueError:
				aux=1
		elif coordenada=='s' or coordenada== "S":
			aux=0
			valor=3
archi.close()