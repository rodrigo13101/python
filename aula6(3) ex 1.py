from datetime import date
hoje = date.today().year
ano = int(input("qual é o seu ano de nacimento?"))
print(f'"então tu tens {hoje-ano} anos"')
if (hoje-ano) <= 9:
    print("e és mirin")
elif (hoje-ano) <= 14:
    print("e és infantil")
elif (hoje-ano) <= 19:
    print("e és junior")
elif (hoje - ano) <= 25:
    print("e és senior")
else:
    print("e és master")

