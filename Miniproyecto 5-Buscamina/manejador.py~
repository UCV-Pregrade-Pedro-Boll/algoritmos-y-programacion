import util
def crearmatriz(M,filas,columnas):
	columnas=columnas-1
	for i in range (filas-1):
		M.append ( ["#"] * columnas )
	return M
def contaminas(M,archivo,filas,columnas):
	if filas==1 and columnas==1:
		M=M
	elif filas==1 and columnas!=1:
		print util.enumerar1(M,filas,columnas)
	elif columnas==1 and filas!=1:
		print util.enumerar2(M,filas,columnas)
	else:
		print util.enumerar(M,filas,columnas)
	return M
def crearmatlogica(mat_log,filas,columnas):
	for i in range (filas):
		mat_log.append ( [0] * columnas )
	return mat_log
def imprimematriz(M,filas,columnas):	
	fil=" "
	print"\n"*2
	for k in range(0,columnas-1):
		fil=fil+" "+str(k)
	print fil 
	for i in range (filas-1):
		print i,
		for j in range (columnas-1):
			print M[i][j],
		print " "
	print "\n"*2
def coordenadas(fil,colum,m,mat_log,mat,filas,columnas):
	res=int()
	if(mat_log[fil][colum]==0):
		if(m[fil][colum]=="*"):
			res=3
			imprimematriz(m,filas,columnas)
			print("Perdiste!")	
		else:
			mat[fil][colum]=m[fil][colum]
			mat_log[fil][colum]=1
			res=1
	else:
		res=0
	return(res)
def contnum(M,m,n):
	l=0
	for i in range(0,m-1):
		for j in range(0,n-1):
			x=M[i][j]
			if x=='*':
				l=l+1
	return(l)
def espacios(M,m,n):
	m2=0
	for i in range(0,m-1):
		for j in range(0,n-1):
			y=M[i][j]
			if y!='*':
				m2=m2+1
	return (m2)