real = float(input('Quantos reais você tem na carteira? R$'))
dolar = real / 5.48
print('Com R${:.2f} você pode comprar US${:.2f}'.format(real, dolar))