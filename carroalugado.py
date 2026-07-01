dias = int(input('digite a quantidade de dias que você alugou o carro:'))
km = float(input('digite quantos km você percorreu com o carro durantes estes dias:'))
n =(60 * dias) + (0.15 * km)
print('o total a ser pago pelo uso do carro é de R${}'.format(n))