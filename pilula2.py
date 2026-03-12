import random
#entrada
cotacao = float(input('Cotacao atual do dolar: '))
#processamento
variacao = random.uniform(-0.015, 0.015)
nova_cotacao = cotacao * (1 + variacao)

#saida
print(f'Variacao simulada: {variacao:.3%}')
print(f'Nova cotacao: R$ {nova_cotacao:.4f}')
#se na hora de rodar o codigo nao ir direto digitar 'pyhon' e o nome da file