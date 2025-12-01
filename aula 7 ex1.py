velo = int(input("a que veloçidade estava a andar?"))
if velo > 80:
    print(f'"estas acima do limite permitido a multa foi gerada no valor de {(velo-80)*2} euros"')
else:
     print(f'"dentro do limite. boa viagem"')

