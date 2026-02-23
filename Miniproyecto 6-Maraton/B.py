nm=(raw_input()).split(" ")
while(int(nm[0])!=0)or(int(nm[1])!=0):
  m=int(nm[0])
  n=int(nm[1])
  matriz=[0 for x in range(m)]
  for i in range(0,m):
    matriz[i]=(raw_input()).split(" ")
  for comienzo in range(0,abs((m-1)-n)):
    sum=0
    for x in range((m-1),-1,-1):
      i=comienzo
      sum=int(matriz[x][i])+sum
      i=i+1
    print sum
    if(comienzo==0):
      menor=sum
    else:
      if(sum<menor):
	menor=sum
  for comienzo2 in range((n-1),abs((m-1)-n),-1):
    sum=0
    for x in range((m-1),-1,-1):
      i=comienzo2
      sum=int(matriz[x][i])+sum
      i=i+1
    if(comienzo2==(n-1)):
      menor2=sum
    else:
      if(sum<menor):
	menor2=sum
  if(menor2<menor):
    print(menor2)
  else:
    print(menor)
  print menor
  nm=(raw_input()).split(" ")
    
