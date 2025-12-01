marca = input("qual marca de carro quer?")
if marca in('ford chevrolet dodge'):
    print( marca,"é americana")
elif marca in('honda toyota suzuki'):
    print( marca,'é asiatica')
elif marca in('bmw peugot citroen'):
    print( marca,'é europeia')
else:
    print("não temos essa marca na base de dados")