uab=(raw_input()).split(" ")
while(int(uab[0])!=0) and (int(uab[1])!=0) and (int(uab[2])!=0):
  lista=set((raw_input()).split(" "))
  lista2=set((raw_input()).split(" "))
  univ=[0 for x in range(int(uab[0]))]
  for x in range(0,int(uab[0])):
    univ[x]=(x+1)
  univ=set(univ)
  union=(lista|lista2)
  inter=(univ-lista)&lista2
  diferencia=lista-lista2
  res=[0 for x in range(int(uab[0]))]
  for x in range(0,int(uab[0])):
    for y in range(0,len(union)):
      if(x==int(union[y])):
	res[x]=1
  print res
  uab=(raw_input()).split(" ")