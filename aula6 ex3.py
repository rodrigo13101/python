salario = int(input("qual é o teu salario?"))
if salario<500:
     print(f'"o reajuste é {salario+(salario*0.15)}"')
elif (salario>=500 and salario<=1000):
    print(f'"o reajuste é {salario+(salario*0.10)}"')
else:
    print(f'"o reajuste é {(salario+(salario*0.05))}"')

