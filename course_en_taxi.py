prix = float(input("Prix au compteur : "))
if prix<0 :
    print("Erreur : prix ou heure invalide")
else:
    heure = int(input("Heure (0 à 23) : "))

    if heure < 0 or heure > 23:
        print("Erreur : heure invalide")
    elif heure>=20 or heure <6:
        prix = prix * 1.50
        print(f"A payer :{prix:.2f} DH")
    else:
        print(f"A payer :{prix:.2f} DH")
      




