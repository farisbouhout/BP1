def rekenmachine():
    try:
        getal1 = float(input("Voer het eerste getal in: "))
    except ValueError:
        print("Dat is geen geldig getal!")
        return

    try:
        getal2 = float(input("Voer het tweede getal in: "))
    except ValueError:
        print("Dat is geen geldig getal!")
        return

    operatie = input("Welke berekening wil je uitvoeren? (+, -, *, /): ")

    match operatie:
        case "+":
            resultaat = getal1 + getal2
        case "-":
            resultaat = getal1 - getal2
        case "*":
            resultaat = getal1 * getal2
        case "/":
            if getal2 != 0:
                resultaat = getal1 / getal2
            else:
                print("Delen door nul kan niet!")
                return
        case _:
            print("Onbekende bewerking!")
            return

    print("Resultaat:", resultaat)

# Start de rekenmachine
rekenmachine()
