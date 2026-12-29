volume = float(input("Volume en m³ : "))

if volume < 0:
    print("Erreur")

elif volume <= 6:
    prix = volume * 2

elif volume <= 20:
    prix = 12 + (volume - 6) * 5

else:
    prix = 82 + (volume - 20) * 8

print(f"À payer : {prix:.2f} DH")