import math
#entrada

assinantes = int(input('Assinantes atuais: '))
mensalidade = float(input('Valor da mensalidade: '))
taxa = float(input('Taxa de crescimento mensal(%): '))/100
meses = int(input('Meses de projeão: '))
#'int' para valores inteiros e 'float' para valores decimais
#processamento
assinantes_finais = assinantes * math.pow((1+taxa), meses)
#'math.pow para potenciacao
# #primeiro valor a base, segundo o valor elevado
receita_final = assinantes_finais + mensalidade 

#saida 
print(f'Assinantes estimados: {assinantes_finais:.0f}')
print(f'Receita mensal R$: {receita_final:.2f}')