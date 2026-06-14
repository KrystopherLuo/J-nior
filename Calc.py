import tkinter as tk

def somar(x, y):
    return x + y
def subtrair(x, y):
    return x - y
def multiplicar(x, y):
    return x * y
def dividir(x,y):
    return x / y

def clique():
    print('botão clicado')

janela = tk.Tk()
janela.geometry("300x200")

botao1 = tk.Button(janela, text="A")
botao1.grid(row=1, column=0)

botao2 = tk.Button(janela, text="B")
botao2.grid(row=1, column=1)

janela.mainloop()