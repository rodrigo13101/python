salario = int(input("qual é o seu salario?"))
casa = int(input("qual o valor da casa?"))
anos = int(input("quantos anos que pagar a casa?"))
if casa/anos*12 <= salario*0.30:
    print(f'"a prestação da casa é inferior a 30% do salario"')
else:
    print(f'"a prestação da casa é superior a 30% do salario"')
