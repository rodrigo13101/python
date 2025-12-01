maior = menor = 0
for n in range(5):
    num = float(input("intruduza um peso"))
    if n == 1:
        maior = menor = num
    if num > maior:
        maior = num
    if num < menor:
        menor = num
print(f'o numero maior é:{maior}')
print(f'o numero menor é:{menor}')


