preco = float(input("Qual é o preço do produto? R$ "))
quantidade = int(input("Quantos produtos você deseja comprar? "))

total = preco * quantidade

print(f"Total da compra: R$ {total:.2f}")

if total >= 300:
    desconto = total * 0.15
    print(f"Desconto VIP de 15%! Economia: R$ {desconto:.2f}")
    print(f"Total com desconto: R$ {total - desconto:.2f}")
elif total >= 100:
    desconto = total * 0.10
    print(f"Total com desconto: R$ {total - desconto:.2f}")
else:
    print("Compras acima de R$ 100 ganham desconto.")
    