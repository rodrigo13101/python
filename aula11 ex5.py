a = int(input("escolha um numero"))
b = input("escolha um sinal(soma,subtação,multiplicação,divisão)")
x = int(input("escolha outro numero"))
if b == 'soma':
    print(f'"{a + x}"')
elif b == 'subtração':
    print(f'"{a - x}"')
elif b == 'multiplicação':
    print(f'"{a * x}"')
elif b == 'divisão':
    print(f'"{a / x}"')
else:
    print('sinal invalido')