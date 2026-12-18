nome = input("Digite seu nome: ")
horaEstudo = int(input("Digite a quantidade de horas que você estuda por semana: "))

mediaHoras = round(horaEstudo/7, 1)
print(f"{nome}, você estuda em média {mediaHoras} horas por dia.")