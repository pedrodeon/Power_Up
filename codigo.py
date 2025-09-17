import pyautogui
import time

pyautogui.PAUSE = 1

# Passo 1: Entrar no sistema da empresa - https://dlp.hashtagtreinamentos.com/python/intensivao/login
# Abrir o chrome
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

time.sleep(3)

# Digitar o site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# Espera 3 segundos

time.sleep(3)

# Passo 2: Fazer login
pyautogui.click(x=915, y=471)

# Email
pyautogui.write("@gmail")
pyautogui.press("tab")

# Senha
pyautogui.write("senha")
pyautogui.press("enter")

time.sleep(3)

# Passo 3: Importar a base de dados de produtos
import pandas

tabela = pandas.read_csv("produtos.csv")

print(tabela)

# Passo 4: Cadastrar 1 produto
for linha in tabela.index:
    pyautogui.click(x=795, y=335)

    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo)

    pyautogui.press("tab")
    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca)

    pyautogui.press("tab")
    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(tipo)

    pyautogui.press("tab")
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)

    pyautogui.press("tab")
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])    
    pyautogui.write(preco_unitario)

    pyautogui.press("tab")
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)

    pyautogui.press("tab")
    obs = str(tabela.loc[linha, "obs"]) 

    if obs != "nan":
        pyautogui.write(obs)

    pyautogui.press("tab")
    pyautogui.press("enter")

    pyautogui.scroll(10000)

# Passo 5: Repetir o cadastro para todos os produtos    


