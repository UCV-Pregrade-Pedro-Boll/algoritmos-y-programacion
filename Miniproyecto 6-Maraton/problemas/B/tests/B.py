n=1
while(n<>0):
	n=int(raw_input())
	li=[0 for x in range(n*2)]
	for x in range (0,n*2,2):
		oso=raw_input()
		oso=oso.split(" ")
		li[x]=oso[0]
		li[x+1]=oso[1]
	print li
	ok=0
	while(ok==0):
		max=int(li[1])
		maxpos=1
		cont=3
		while(cont<(n*2)):
			if(int(li[cont])>max):
				max=int(li[cont])
				maxpos=cont
			cont=cont+2
		cont=1
		while(cont<(n*2)):
			print li[cont]
			if(max==int(li[cont]))and(cont!=maxpos):
				li[cont]=-1
				li[maxpos]=-1
				ok=0
				break
			else:
				ok=1
			cont=cont+2
		cont=1
		while(cont<(n*2)):
			if(li[cont]==-1):
				ok=1
			else:
				ok=0
			cont=2
	if(maxpos==-1):
		print("No hay un lider de grupo")
	else:
		print(li[maxpos-1])
	if(n==4):
		n=0
		
		
		
		
