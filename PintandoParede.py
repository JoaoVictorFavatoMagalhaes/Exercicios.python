largura = float(input('Digite a largura da parede: '))
altura = float(input('Digite a altura da parede: '))
area = largura * altura
print('Sua parede tem a dimensão de {} x {} e sua area é de {} metros quadrados.'.format(largura, altura, area))
tinta = area / 2
print('Para pintar essa parede, você precisa de {:2} litros de tinta.'.format(tinta))