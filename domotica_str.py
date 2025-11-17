h = ""                 # Guardem tots els productes en un string
nom_ultim_client: str = ""  # Guardarem el nom del client de l'últim tiquet


# Afegir un producte al string h
def afegir_producte():
    global h
    nom: str = input("Introdueix el nom del producte: ")

    # Demanar preu
    while True:
        try:
            preu: float = float(input("Introdueix el preu unitari: "))
            break
        except:
            print("Format incorrecte.")

    # Demanar quantitat
    while True:
        try:
            quantitat: int = int(input("Introdueix la quantitat: "))
            break
        except:
            print("Format incorrecte.")

    # Format: nom;preu;quantitat
    producte: str = f"{nom};{preu};{quantitat}"

    # Afegir al string h
    if h == "":
        h = producte
    else:
        h = h + "|" + producte

    print("Producte afegit!")


# Mostrar el tiquet
def generar_tiquet(nom_client: str, h):
    print("\n==============================================")
    print(f"Client: {nom_client}")
    print("Producte\tQuantitat\tPreu unit.\tSubtotal")
    print("--------------------------------------------------")

    total: float = 0.0

    productes: list[str] = h.split("|")

    for p in productes:
        nom, preu_str, quantitat_str = p.split(";")

        preu = float(preu_str)
        quantitat = int(quantitat_str)

        subtotal: float = preu * quantitat
        total += subtotal

        print(f"{nom:<12}\t{quantitat:<9}\t{preu:<9.2f}€\t{subtotal:.2f}€")

    iva: float = total * 0.10
    total_final: float = total + iva

    print("--------------------------------------------------")
    print(f"Total sense IVA:\t{total:>10.2f} €")
    print(f"IVA (10%):\t\t{iva:>10.2f} €")
    print(f"TOTAL A PAGAR:\t\t{total_final:>10.2f} €")
    print("==============================================\n")


# Crear una comanda nova
def nova_comanda():
    global h, nom_ultim_client

    h = ""   # Reiniciem comanda

    nom_ultim_client = input("Nom del client: ")

    afegir_producte()

    while True:
        resposta: str = input("Vols afegir un altre producte? (S/N): ").upper()

        if resposta == "S":
            afegir_producte()
        elif resposta == "N":
            generar_tiquet(nom_ultim_client, h)
            break
        else:
            print("Opció no vàlida.")


# Menú principal
def menu():
    global h, nom_ultim_client

    while True:
        print("1. Nova comanda")
        print("2. Afegir productes a la comanda")
        print("3. Mostrar últim tiquet")
        print("4. Sortir")

        try:
            opcio: int = int(input("Tria una opció: "))
        except:
            print("Introdueix un número.")
            continue

        match opcio:
            case 1:
                nova_comanda()

            case 2:
                if h == "":
                    print("No hi ha cap comanda. Crea-la primer!")
                else:
                    afegir_producte()

            case 3:
                if h == "":
                    print("No hi ha cap comanda per mostrar.")
                else:
                    generar_tiquet(nom_ultim_client, h)

            case 4:
                print("Sortint...")
                break

            case _:
                print("Opció incorrecta.")


# Executar el programa
if __name__ == "__main__":
    menu()
