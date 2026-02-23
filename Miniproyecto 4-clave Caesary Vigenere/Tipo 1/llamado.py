import grupo2
import grupo1
ciclo=1
while(ciclo==1):
	op=raw_input("(1) Codificar y Decodificar Caesar \n (2) Codificar y Decodificar Vigenere\n   (3) Integrantes\n    (4) Salir \n   ")
	if(op=="1"):
		cadena=raw_input("Codigo: ")
		k=input("numero: ")
		cadena = grupo1.CodificarCaesar(cadena,k)
		print "Codificado: "+cadena
		print "Decodificado: "+grupo2.DecodificarCaesar(cadena,k)
		print""
	elif(op=="2"):
		cadena=raw_input("Codigo: ")
		clave=raw_input("Clave: ")
		cadena=grupo2.CodificarVigenere(cadena,clave)
		print"\nCodificado: "+cadena+"\n"
		print "\nDecodificado: "+ grupo1.DecodificarVigenere(cadena,clave)
		print""
	elif(op=="3"):
		grupo2.MostrarIntegrantes()
		grupo1.MostrarIntegrantes()
	elif(op=="4"):
		ciclo=0

# ------------------------------------------------
#   llamado.py
#   Total lineas: 25
#   Lineas de Codigo: 25, Comentarios: 0
# ------------------------------------------------
