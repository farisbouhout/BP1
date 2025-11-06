# Simpele rekenmachine
# Dit programma vraagt twee getallen en een bewerking, en geeft het resultaat

def rekenmachine():
    # Vraag twee getallen
    getal1 = float(input("Voer het eerste getal in: "))
    getal2 = float(input("Voer het tweede getal in: "))

    # Vraag welke bewerking
    print("Welke bewerking wil je uitvoeren?")
    print("1: Optellen")
    print("2: Aftrekken")
    print("3: Vermenigvuldigen")
    print("4: Delen")

    keuze = input("Voer je keuze in (1/2/3/4): ")

    # Switch-case logica met if-elif-else
    if keuze == "1":
        resultaat = getal1 + getal2
        print(f"Resultaat: {getal1} + {getal2} = {resultaat}")
    elif keuze == "2":
        resultaat = getal1 - getal2
        print(f"Resultaat: {getal1} - {getal2} = {resultaat}")
    elif keuze == "3":
        resultaat = getal1 * getal2
        print(f"Resultaat: {getal1} * {getal2} = {resultaat}")
    elif keuze == "4":
        if getal2 != 0:
            resultaat = getal1 / getal2
            print(f"Resultaat: {getal1} / {getal2} = {resultaat}")
        else:
            print("Delen door nul is niet toegestaan!")
    else:
        print("Ongeldige keuze!")

# Roep de functie aan
rekenmachine()
