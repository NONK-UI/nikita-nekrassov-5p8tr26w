# Ülesanne 1: Saatmistasu
#
#   E-pood lisab tellimusele 5 eurot saatmistasu, kui tellimus on alla 50 euro.
#   Küsi kasutajalt tellimuse summa. Kui see on alla 50, liida sellele 5. Prindi
#   summa, mida tuleb maksta.
#
#   sisend 1  tellimuse summa eurodes (täisarv)
#   väljund   prindi summa, mida tuleb maksta
#
# Kontrolli: python test.py 1

# saatmistasu
tellimus = int(input("sisesta tellimuse summa "))
saatmistasu = 5

if tellimus < 50:
	kokku = tellimus + saatmistasu
else:
	kokku = tellimus

print(kokku)


