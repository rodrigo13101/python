par = 0
impar = 0
ni = int(input("escolha numeros até inserir 0:"))
while ni != 0:
    if ni % 2 == 0:
        par +=1
        ni = int(input("escolha numeros até inserir 0:"))
    if ni % 2 != 0:
        impar +=1
        ni = int(input("escolha numeros até inserir 0:"))
print(f'dos numeros que inseriste tem {par} pares')
print(f'dos numeros que inseriste tem {impar} pares')

