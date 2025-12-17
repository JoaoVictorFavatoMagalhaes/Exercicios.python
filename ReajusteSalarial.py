salario = float(input('Digite o salario da funcionario? R$'))
novo = salario + (salario * 15 / 100)
print('O funcionario que recebia R${:.2F}, passa a receber com 15% de aumento R${:.2F}'.format(salario, novo))