ano = int(input("Digite um ano: "))

if ano % 4 == 0 and ano % 100 != 0:
    print("bissexto")
else: 
    print("nao bissexto")