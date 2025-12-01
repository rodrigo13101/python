q = input('intruduza uma frase')
r = input('escolha uma letra')
c = 0
for x in q:
    if x == r:
        c += 1

print (f'{c}')