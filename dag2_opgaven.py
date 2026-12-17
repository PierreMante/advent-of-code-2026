with open('input2', 'r') as file:
    instructies = file.read()
# print(content)

lampvolgorde = 'roygbv'
# print(lampvolgorde)
test = lampvolgorde.index('y')
# print(test)



huidige_lampje = 'r'

totale_afstand = 0

for volgende_lampje in instructies:  
    # vind de afstand naar volgende lampje
    huidige_locatie = lampvolgorde.index(huidige_lampje)
    print(volgende_lampje)
    volgende_locatie = lampvolgorde.index(volgende_lampje)
    afstand = volgende_locatie - huidige_locatie
    #if afstand == 0:
     #   afstand = 6
    if afstand <= 0:
        afstand += 6
    totale_afstand = totale_afstand + afstand



    huidige_lampje = volgende_lampje

  #  print(lampje)
print(totale_afstand)

len(instructies)
print(len(instructies))
langste_afstand = (985 * 6)+(5 * 5)
print(langste_afstand)
print(set(list(instructies)))


