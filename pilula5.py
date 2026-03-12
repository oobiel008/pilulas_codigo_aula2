import locale 
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
r1 = float(input('Digite a receita mes 01: '))
r2 = float(input('Digite a receita mes 02: '))
r3 = float(input('Digite a receita mes 03: '))
total = r1+r2+r3
print(f'Mes 1: {locale.currency(r1, grouping=True)}')
print(f'Mes 2: {locale.currency(r2, grouping=True)}')
print(f'Mes 3: {locale.currency(r3, grouping=True)}')
print(f'Total: {locale.currency(total, grouping=True)}')