# Ülesanne 3: Nädala sammud
#
#   Telefon loeb iga päev su samme. Kõigepealt küsi, mitu päeva on, ja siis iga
#   päeva sammud eraldi. Liida tsükliga kõik sammud kokku ja prindi summa. Kui
#   päevi pole, prindi 0.
#
#   sisend 1  iga päeva sammud (kõigepealt mitu arvu tuleb, siis iga arv eraldi real)
#   väljund   prindi kõik sammud kokku
#
# Kontrolli: python test.py 3


# nadala sammud
paevad = int(input("mitu paeva on "))
kokku = 0

for i in range(paevad):
	sammud = int(input("sisesta sammud "))
	kokku = kokku + sammud

print(kokku)
