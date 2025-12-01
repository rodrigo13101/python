pais = input("escolha um pais da europa para ganhar um premio")
match pais:
    case "portugal":
        print("parabns, tu ganhaste")
    case "frança":
        print("parabens, tu ganhaste")
    case "italia":
        print("parabens, tu ganhaste")
    case "polonia":
        print("parabens, tu ganhaste")
    case "dinamarca":
        print("parabens, tu ganhaste")
    case "russia":
        print("parabens, tu ganhaste")
    case _:
        print("tu perdeste")