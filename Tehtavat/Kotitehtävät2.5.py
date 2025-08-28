#Tehtävä 5

#Syötteet
leiviskat = float(input('Anna leiviskät:'))
naulat = float(input('Anna naulat:'))
luodit = float(input('Anna luodit:'))

#Muuntaminen luodeiksi
luodit_yhteensa = leiviskat * 20 * 32 + naulat * 32 + luodit

#Muuntaminen grammoiksi
grammat_yhteensa = luodit_yhteensa * 13.3

#Muuntaminen kilogrammoiksi ja grammoiksi
kilot = int(grammat_yhteensa // 1000)
grammat = grammat_yhteensa % 1000


print(f'Massa nykymittojen mukaan: {kilot} kilogramma ja {grammat:.2f} grammaa')



