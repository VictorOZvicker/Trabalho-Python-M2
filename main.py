from Exercicios import Exer01, Exer02, Exer03, Exer04, Exer05, Exer06, Exer07, Exer08, Exer09, Exer10

def menu():
    print("Menu de Exercícios:")
    print("1 - Exercício 01")
    print("2 - Exercício 02")
    print("3 - Exercício 03")
    print("4 - Exercício 04")
    print("5 - Exercício 05")
    print("6 - Exercício 06")
    print("7 - Exercício 07")
    print("8 - Exercício 08")
    print("9 - Exercício 09")
    print("10 - Exercício 10")
    print("0 - Sair")

def menu_escolha():
    invalid_choice = True

    menu()
    while invalid_choice:
        escolha = int(input("Escolha um numero de 0 - 10 \n"))
        if(escolha < 0 or escolha > 10):
            invalid_choice = True
        else:
            invalid_choice = False
    return escolha

def executa_escolha(escolha):
    if(escolha == 1):
        Exer01.exer01()
    elif(escolha == 2):
        Exer02.exer02()
    elif(escolha == 3):
        Exer03.exer03()
    elif(escolha == 4):
        Exer04.exer04()
    elif(escolha == 5):
        Exer05.exer05()
    elif(escolha == 6):
        Exer06.exer06()
    elif(escolha == 7):
        Exer07.exer07()
    elif(escolha == 8):
        Exer08.exer08()
    elif(escolha == 9):
        Exer09.exer09()
    elif(escolha == 10):
        Exer10.exer10()

def main():
    while True:
        escolha = menu_escolha()
        if(escolha == 0):
            return
        else:
            executa_escolha(escolha)

main()