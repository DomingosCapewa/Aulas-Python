
import os


mensagns = []

nome = input("Nome: ")

while True:
     #limpando o terminal
     os.system('cls')

     if len(mensagns) > 0:
          for m in mensagns:
               print(m['nome'], "-", m['texto'])
          print("_______________________")

     texto = input("mensagem: ")
     if texto == "fim":
          break
      
mensagns.append({
           "nome": nome,
           "texto": texto
      })