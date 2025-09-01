print ("Calculo de IMC :")

peso = float(input("Digite seu peso :"))
altura = float(input("Digite sua altura :"))
imc = peso / (altura * altura)
print(f"Exibir resultado do IMC: {imc:.2f} ")


if (imc < 18.5):
    print("Abaixo do peso")
elif (imc >= 18.5 and imc <= 24.9):
    print("Peso normal")
elif (imc >= 25.0 and imc <= 29.9):
    print("Sobrepeso")
elif (imc >= 30.0 ):
    print("Obesidade")  
else :
    print()    



