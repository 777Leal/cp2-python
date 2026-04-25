nome = input("Digite aqui o seu nome: ")

def fazer_pergunta(numero):
    while True:
        if numero == 1:
            resposta = input("Você telefonou para a vítima? (S ou N): ").upper();
            print("\n")
        elif numero == 2:
            resposta = input("Você esteve no local do crime? (S ou N): ").upper();
            print("\n")
        elif numero == 3:
            resposta = input("Você mora próximo a vítima? (S ou N): ").upper();
            print("\n")
        elif numero == 4:
            resposta = input("Você possuía alguma dívida com a vítima? (S ou N): ").upper();
            print("\n")
        elif numero == 5:
            resposta = input("Você já trabalhou com a vítima? (S ou N): ").upper();
            print("\n")
        else:
            resposta = 0;
            break

        resposta = resposta.upper()

        if resposta == "S" or resposta == "SIM":
            resposta = 1;
            return resposta
        elif resposta == "N" or resposta == "NÃO":
            resposta = 0;
            return resposta
        else:
            print("ATENÇÃO! Resposta inválida, digite novamente: \n")

def classificar_investigado(total):
    if total <= 1:
        return "foi considerado: INOCENTE."
    elif total == 2:
        return "foi considerado: SUSPEITO, portanto SERÁ INVESTIGADO."
    elif total == 3 or total == 4:
        return "foi considerado: envolvido, POSSÍVEL CÚMPLICE. ."
    else:
        return "foi considerado: MAIOR SUSPEITO DO CRIME."

print("\n Este é o sistema de INVESTIGAÇÃO \n");
print(f"Pessoa investigada --> {nome}");
print("Responda com atenção: \n");

total = 0
contador = 1

while contador <= 5:
    resposta = fazer_pergunta(contador);
    total = total + resposta;
    contador = contador + 1;

classificado = classificar_investigado(total)

print(f"Após analisar as respostas, o investigado {nome}, {classificado}")