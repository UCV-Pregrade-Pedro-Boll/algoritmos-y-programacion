n="1"
while n != "0":
	n=int(raw_input(""))
	li=[0 for x in range(n)]
	for n in range (0,n):
		oso=raw_input("")
		oso=oso.split(" ")
		li[0]=oso[0]
		li[1]=oso[1]
	ok=0
	while(ok==0):
		max=0
		maxpos="-1"
		for cont in range(1,n,2):
			if(max==li[cont]):
				ok=0
				li[cont]=0
				break
			elif(li[cont]<max):
				max=li[cont]
				maxpos=cont
			ok=1
	if(maxpos=="-1"):
		print("No hay un lider de grupo")
	else:
		print(li[maxpos-1])
		
		
		
		
