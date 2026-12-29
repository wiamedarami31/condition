n1= int(input("Premier nombre :"))
n2= int(input("Deuxième nombre :"))
if n1==0 or n2==0:
    print("Produit null")
elif(n1>0 and n2>0) or (n1<0 and n2<0) :
    print("Produit positif")
else:
    print("Produit négatif")

