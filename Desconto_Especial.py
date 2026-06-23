print("Desconto Especial!! Apenas válido para compras de mais de 100 reais ou para clientes vip")
compra = float(input("Valor da sua compra: "))
cliente_vip = input("Cliente vip? ").lower() == "sim"
if compra > 100 or cliente_vip:
    print("Seu desconto será de 50%. Parabéns!")
else:
    print("Infelizmente não receberá desconto. Desculpe")