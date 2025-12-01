kwh = int(input("quantos kwh foram usados?"))
inst = input("qual é o tipo de instalação (R,C,I)?")
if kwh <= 500 and inst == 'R':
    print(f'"tens de pagar {kwh*0.40} euros"')
elif kwh > 500 and inst == 'R':
    print(f'"tens de pagar {kwh*0.65} euros"')
elif kwh <= 1000 and inst == 'C':
    print(f'"tens de pagar {kwh*0.55} euros"')
elif kwh > 1000 and inst == 'C':
    print(f'"tens de pagar {kwh*0.60} euros"')
elif kwh <= 1000 and inst == 'I':
    print(f'"tens de pagar {kwh*0.55} euros"')
elif kwh >1000 and inst == 'I'
    print(f'"tens de pagar {kwh*0.60} euros"')
else:
    print(f'"não meteu uma instalação certa"')