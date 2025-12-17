preço = float(input('Digite o valor do produto: '))
novo = preço - (preço * 5 / 100)
print('O produto que custava R${:.2F}, na promoção ira custar com 5% de desconto R${:.2f}'.format(preço, novo))