comprimento_da_barra=float(input("digite comprimento da barra: "))
distancia=float(input("digite a distância da carga até o ponto A: "))
carga=float(input("digite a carga pontual: "))
Vb=(distancia*carga)/comprimento_da_barra
Va=(carga-Vb)
print(f"o valor de Va é: {Va}")
print(f"o valor de Vb é: {Vb}")
