# Ülesanne 4: Pakasepäevad
#
#   Sa panid talvel kirja iga päeva temperatuuri. Kõigepealt küsi, mitu päeva
#   on, ja siis iga päeva temperatuur eraldi. Loe tsükliga kokku, mitu päeva oli
#   alla 0 kraadi, ja prindi see arv.
#
#   sisend 1  iga päeva temperatuur (kõigepealt mitu arvu tuleb, siis iga arv eraldi real)
#   väljund   prindi mitu päeva oli alla 0 kraadi
#
# Kontrolli: python test.py 4
mitu = int(input("Mitu paeva on: "))
pakasepaevad = 0

for i in range(mitu):
    temp = float(input("Sisesta temparatuur: "))
    if temp < 0:
        pakasepaevad = pakasepaevad + 1

print("Alla 0 kraadi oli:", pakasepaevad)
