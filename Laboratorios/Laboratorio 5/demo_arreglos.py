lista=["daniel",3,"hola"]
# print (lista[0])
#n=len(lista)
#otra=lista[0:2]

# Estas son lineas de odigo para recorrer una lista:

for elem in lista:
	print (elem)
	
# Otra forma de hacerlo seria :

for i in range (0,len(lista)):
	print (lista[i])
	
# Algunas funciones de python  para las listas son

li=[] # Esta linea Esta vacia

# el li. indica la lista donde se realizara la funcion OJO

li.append("nuevo")  # Agrega a lista indicada  lista.append  en el ejemplo quedaria ["nuevo"]
li.insert (0,"chao") # Se agrega un elemente el cual definimos en la posicion (#,elemento)
li.extend (["xyz","viejo","papa"]) # Une una lista  con otra indicada 
li[0]="papa"	 #  Con este comando sobreescribimos el caracter en la posicion indicada!

# Otra Funciones muy utiles son el index y el "variable" in "lista":

if "chao" in li: # busca el sring dentro de la linea
	ind= li.index("chao") #  Con el lista.index  podemos buscar la posicion dentro de la lista
	print "Chao esta en la pos; ",ind
else:
	print "chao no se encontro"
if "papa" in li: # con esta condicion si esta consigue un elemento de la lista 
	li.remove("papa") # procedera con el comando lista.remove quitara el elemento indicado"
	print (li)