num = int(input('Digite o numero que voce desejar ver sua tabuada: '))
print('-' * 15)
print('{} x {:2} = {}'.format(num, 1, (num*1)))
print('{} x {:2} = {}'.format(num, 2, (num*2)))
print('{} x {:2} = {}'.format(num, 3, (num*3)))
print('{} x {:2} = {}'.format(num, 4, (num*4)))
print('{} x {:2} = {}'.format(num, 5, (num*5)))
print('{} x {:2} = {}'.format(num, 6, (num*6)))
print('{} x {:2} = {}'.format(num, 7, (num*7)))
print('{} x {:2} = {}'.format(num, 8, (num*8)))
print('{} x {:2} = {}'.format(num, 9, (num*9)))
print('{} x {:2} = {}'.format(num, 10, (num*10)))
print('-' * 15)

# ou usado o laço de repettição abaixo :

num = int(input('Digite o número que você deseja ver a tabuada: '))
print('-' * 15)
for i in range(1, 11):
    print('{} x {:2} = {}'.format(num, i, num * i))
print('-' * 15)
