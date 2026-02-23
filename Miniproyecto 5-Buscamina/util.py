def enumerar1(li,m,n):
	for j in range (0,n):
		if li[0][j]!="*":
			cont=0
			if j==0:	
				if li[0][j+1]=="*":
					cont=cont+1
			if j>0 and j<n:
				if li[0][j+1]=="*":
					cont=cont+1
				if li[0][j-1]=="*":
					cont=cont+1
			if j==n:
				if li[0][j-1]=="*":
					cont=cont+1
			li[0][j]=cont
	return ()
def enumerar2(li,m,n):
	for j in range (0,m):
		if li[j][0]!="*":
			cont=0
			if j==0:	
				if li[j+1][0]=="*":
					cont=cont+1
			if j>0 and j<m:
				if li[j+1][0]=="*":
					cont=cont+1
				if li[j-1][0]=="*":
					cont=cont+1
			if j==m:
				if li[j-1][0]=="*":
					cont=cont+1
			li[j][0]=cont
	return ()
def enumerar(li,m,n):
	for i in range (0,m):
		for j in range (0,n):
			if li[i][j]!="*":
				cont=0
				if i==0 and j==0 :
					if li[i][j+1]=="*":
						cont=cont+1
					if li[i+1][j+1]=="*":
						cont=cont+1
					if li[i+1][j]=="*":
						cont=cont+1
				elif i==m and j==0:
					if li[i][j+1]=="*":
						cont=cont+1
					if li[i-1][j]=="*":
						cont=cont+1
					if li[i-1][j+1]=="*":
						cont=cont+1
				elif i==m and j==n:
					if li[i][j-1]=="*":
						cont=cont+1
					if li[i-1][j]=="*":
						cont=cont+1
					if li[i-1][j-1]=="*":
						cont=cont+1
				elif i==0 and j==n:
					if li[i+1][j]=="*":
						cont=cont+1
					if li[i][j-1]=="*":
						cont=cont+1
					if li[i+1][j-1]=="*":
						cont=cont+1
				elif i==0 and j>0 and j<n-1:
					if li[i][j+1]=="*":
						cont=cont+1
					if li[i][j-1]=="*":
						cont=cont+1
					if li[i+1][j+1]=="*":
						cont=cont+1
					if li[i+1][j]=="*":
						cont=cont+1
					if li[i+1][j-1]=="*":
						cont=cont+1
				elif j==0 and i>0 and i<m-1:
					if li[i][j+1]=="*":
						cont=cont+1
					if li[i-1][j+1]=="*":
						cont=cont+1
					if li[i+1][j]=="*":
						cont=cont+1
					if li[i-1][j]=="*":
						cont=cont+1
					if li[i+1][j+1]=="*":
						cont=cont+1
				elif j==n and i>0 and i<m-1:
					if li[i-1][j]=="*":
						cont=cont+1
					if li[i-1][j-1]=="*":
						cont=cont+1
					if li[i][j-1]=="*":
						cont=cont+1
					if li[i+1][j-1]=="*":
						cont=cont+1
					if li[i+1][j]=="*":
						cont=cont+1
				elif i==m and j>0 and j<n-1:
					if li[i][j+1]=="*":
						cont=cont+1
					if li[i][j-1]=="*":
						cont=cont+1
					if li[i-1][j-1]=="*":
						cont=cont+1
					if li[i-1][j+1]=="*":
						cont=cont+1
					if li[i-1][j]=="*":
						cont=cont+1	
				elif i>0 and i <m-1 and j>0 and j<n-1:
					if li[i][j+1]=="*":
						cont=cont+1
					if li[i][j-1]=="*":
						cont=cont+1
					if li[i+1][j]=="*":
						cont=cont+1
					if li[i+1][j-1]=="*":
						cont=cont+1
					if li[i+1][j+1]=="*":
						cont=cont+1	
					if li[i-1][j-1]=="*":
						cont=cont+1
					if li[i-1][j]=="*":
						cont=cont+1
					if li[i-1][j+1]=="*":
						cont=cont+1
				li[i][j]=cont
	return " "