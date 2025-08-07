def soma(num1, num2):  # Definição da função soma
    calculo = num1 + num2
    

# Solicita os números do usuário antes de chamar a função
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

soma(num1, num2)  # Chamada da função com parâmetros

def subtracao():
    sub = 10 - 2
    print(f'O resultado da subtração é: {sub}')

subtracao()

def multiplicacao():
    mult = 10 * 2
    file = 'arquivo.txt'

multiplicacao()

file = arquivo'arquivo.txt


#print(f'O resultado da multiplicação é: {mult}')
#Abertura de arquivo

#Abertura somente para leitura
arquivo_leitura = open(file,"r")

#Abertura para escrita
arquivo_escrita = open(file,"w")
arquivo_escrita.write("Texto a ser escrito")

#Abertura de arquivos binários
arquivo_binário = open(file,"wb")

#escrita