import statistics as st 
lote1 = int(input('Producao de lote1: '))
lote2 = int(input('Producao de lote2: '))
lote3 = int(input('Producao de lote3: '))
media = st.mean( (lote1, lote2, lote3) )
desvio = st.stdev( (lote1, lote2, lote3))

print(f'Media: {media:.2f}')
print(f'Desvio padrao: {desvio:.2f}')

