import math

# dane do menu
menu_tittle = '------MENU--------'
opcja1 = '1.Brutto -> netto'
opcja2 = '2.Netto -> Brutto'
opcja3 = '3.Wyjście'
# wzory
#netto_wzor = '0.8 * (brutto)'
#brutto_wzor = '10 / 8 * netto'
# liczba = int(input('Wybierz opcje: '))
while True:
    print(menu_tittle)
    print(opcja1)
    print(opcja2)
    print(opcja3)
    # wybor uzytkownika
    wybor = (input('Wybór:'))
    # logika wyboru
    if wybor == '1':
        brutto = float(input('Podaj kwote Brutto:'))
        print('Netto', float(brutto * 0.8), 'zł')
        continue
    elif wybor == '2':
        netto = float(input('Podaj kwote Netto:'))
        print('Brutto', float(netto * 1.2), 'zł')
        continue
    else:
        break
print('To już koniec!', 'Dziękuję.')
input()
