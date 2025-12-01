par = int(input("escolha o numero iniçial"))
parr = int(input("escolha o numero final"))
if par%2 == 0:
    for parrr in range(par,parr,2):
        print(f'"{parrr+2}"')
if par%2 != 0:
    for parrrr in range(par,parr,2):
        print(f'"{parrrr+1}"')
