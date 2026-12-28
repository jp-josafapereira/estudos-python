produtos = ["arroz", "feijão", "café"]
precos = [25.500, 8.90, 15.00]

for produto in produtos:
    print(produto)

for produto in produtos:
        print(produto)

total = 0

for preco in precos:
    total = total + preco

print(f"Total da compra: R$ {total:.2f}")

if total >= 300:
     desconto = total * 0.15
     print(f"Desconto VIP de 15%! Total: R$ {total - desconto:.2f}")
elif total >= 100:
     desconto = total * 0.10
     print(f"Desconto de 10%! Total: R$ {total - desconto:.2f}")
else:
     print("Compras acima de R$ 100 ganham desconto.")