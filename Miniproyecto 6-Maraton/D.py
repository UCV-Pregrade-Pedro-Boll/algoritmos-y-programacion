ciclo=int(raw_input())
while(ciclo==1):
  sum=0
  ok=1
  for i in range(0,9):
    linea=(raw_input()).split(" ")
    sum2=0
    for j in range(0,9):
      sum=int(linea[j])+sum
      sum2=int(linea[j])+sum2
    if(sum2!=45):
      ok=0
  if(sum==405)and(ok==1):
    print("SI")
  else:
    print("NO")
  ciclo=int(raw_input())