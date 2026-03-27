import pyautogui
import time
import pandas as pd

pyautogui.PAUSE = 5.5


pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.click(x=419, y=561)
pyautogui.click(x=127, y=351)
pyautogui.click(x=129, y=419)
time.sleep(20)
tabela = pd.read_csv("Book.csv", sep=';')
tabela.columns = tabela.columns.str.strip().str.lower()
tabela2 = pd.read_csv("coberturas.csv", sep=',')
tabela2.columns = tabela2.columns.str.strip().str.lower()
data = time.strftime("%d/%m/%Y")



for linha in tabela.index:

    renovacao = str(tabela.loc[linha, "renovacao"])
    cpf = str(tabela.loc[linha, "cpf"])
    cep = str(tabela.loc[linha, "cep"])
    data_nascimento = str(tabela.loc[linha, "data_nascimento"])
    sexo = str(tabela.loc[linha, "sexo"])
    estado_civil = str(tabela.loc[linha, "estado_civil"])
    categoria = str(tabela.loc[linha, "categoria"])
    placa = str(tabela.loc[linha, "placa"])
    nome = str(tabela.loc[linha, "nome"])
    bonus = str(tabela.loc[linha, "bonus"])
    congenere = str(tabela.loc[linha, "congenere"])

    carro_reserva = str(tabela2.loc[linha, "carro_reserva"])
    danos_morais = str(tabela2.loc[linha, "danos_morais"])
    danos_materiais = str(tabela2.loc[linha, "danos_materiais"])
    danos_corporais = str(tabela2.loc[linha, "danos_corporais"])
    app = str(tabela2.loc[linha, "app"])
    assistencia = str(tabela2.loc[linha, "assisencia"])
    vidros = str(tabela2.loc[linha, "vidros"])
    martelinho_de_ouro = str(tabela2.loc[linha, "matelo_de_ouro"])
    reparos_rapidos = str(tabela2.loc[linha, "reparos_rapidos"])

    if renovacao == "n" or renovacao == "N":
        pyautogui.click(x=616,y=539)
        pyautogui.write(cpf)
        pyautogui.click(x=800, y=369)
        time.sleep(8)
        pyautogui.click(x=872,y=528)
        pyautogui.write(cep)
        pyautogui.scroll(-650)
        pyautogui.click(x=925,y=507)
        if estado_civil == "solteiro":
            pyautogui.click(x=917,y=580)
        elif estado_civil == "casado":
            pyautogui.click(x=931,y=619)
        pyautogui.click(x=485,y=580)
        pyautogui.write("adm")
        pyautogui.click(x=420,y=446)
        pyautogui.scroll(-600)
        pyautogui.click(x=513,y=354)
        if placa == "nan":
            pyautogui.click(x=829,y=419)
            time.sleep(30)
        else:
            pyautogui.write(placa)
        pyautogui.click(x=783,y=288)
        pyautogui.scroll(-1200)
        pyautogui.scroll(-500)
        pyautogui.click(x=553,y=216)
        pyautogui.click(x=478,y=334)
        pyautogui.click(x=887,y=221)
        pyautogui.click(x=899,y=338)
        pyautogui.click(x=583,y=279)
        pyautogui.click(x=363,y=439)
        pyautogui.click(x=471,y=345)
        pyautogui.click(x=398,y=443)
        pyautogui.click(x=516,y=424)
        pyautogui.click(x=463,y=486)
        pyautogui.click(x=892,y=427)
        pyautogui.click(x=948,y=489)
        pyautogui.click(x=550,y=500)
        pyautogui.click(x=334,y=551)
        pyautogui.click(x=936,y=500)
        pyautogui.click(x=909,y=592)
        pyautogui.scroll(-650)
        pyautogui.click(x=468,y=242)
        if categoria == "carro":
            pyautogui.click(x=551,y=391)
        elif categoria == "moto":
            pyautogui.click(x=551,y=327)
        pyautogui.click(x=952,y=435)
        if carro_reserva == "nan":
            pyautogui.click(x=932,y=378)
        elif carro_reserva == "7dias":
            pyautogui.click(x=888,y=454)
        elif carro_reserva == "15dias":
            pyautogui.click(x=894,y=499)
        else:
            pass
        pyautogui.click(x=800, y=349)
        if danos_morais == "nan":
            pass
        else:
            pyautogui.click(x=509, y=667, clicks=2)
            pyautogui.hotkey("ctrl", "a")
            pyautogui.press("backspace")
            pyautogui.write(danos_morais)
        if danos_materiais == "nan":
            pass
        else:
            pyautogui.click(x=582, y=590, clicks=2)
            pyautogui.hotkey("ctrl", "a")
            pyautogui.press("backspace")
            pyautogui.write(danos_materiais)
        if danos_corporais == "nan":
            pass
        else:
            pyautogui.click(x=910, y=601)
            pyautogui.hotkey("ctrl", "a", clicks=2)
            pyautogui.press("backspace")
            pyautogui.write(danos_corporais)
        if app == "nan":
            pass
        else:
            pyautogui.click(x=944, y=665, clicks=2)
            pyautogui.hotkey("ctrl", "a")
            pyautogui.press("backspace")
            pyautogui.write(app)
        if assistencia == "nan":
            pass
        elif assistencia != "nan": 
            pyautogui.click(x=907, y=382)
            if assistencia == "200k":
                pyautogui.click(x=897, y=405)
            elif assistencia == "500k":
                pyautogui.click(x=906,y=435)
            elif assistencia == "1000k":
                pyautogui.click(x=873,y=478)
        if vidros == "nan":
            pass
        elif vidros != "nan":
            pyautogui.click(x=647, y=458)
        if vidros == "basico":
            pyautogui.click(x=457, y=469)
        elif vidros == "vip":
            pyautogui.click(x=524, y=530)
        if martelinho_de_ouro == "nan":
            pass
        pyautogui.scroll(-400)
        if martelinho_de_ouro == "sim":
            pyautogui.click(x=555, y=615)
        else:
            pass
        if reparos_rapidos == "sim":
            pyautogui.click(x=296, y=613)
        else:
            pass
        pyautogui.scroll(-1000)
        pyautogui.click(x=1281, y=705)
        time.sleep(490)
        pyautogui.click(x=1261,y=705)
        time.sleep(2)
        pyautogui.click(x=1008, y=391)
        pyautogui.scroll(-1000)
        pyautogui.scroll(-1000)
        pyautogui.click(x=928, y=689)
        time.sleep(2)
        pyautogui.click(x=857, y=511)
        time.sleep(2)
        pyautogui.click(x=1041, y=657)
        pyautogui.write(f"{nome}.cotação")
        pyautogui.click(x=519, y=677)
    else:
        pyautogui.click(x=478, y=372)
        pyautogui.click(x=598, y=531)
        if congenere == "allianz":
            pyautogui.click(x=447, y=384)
            pyautogui.scroll(-100)
            pyautogui.click(x=972, y=364)
            pyautogui.write(cpf)
            pyautogui.click(x=809, y=228)
            time.sleep(5)
            pyautogui.click(x=531, y=452)
            pyautogui.write(cep)
            pyautogui.click(x=916, y=461)
            pyautogui.write("12345")
            pyautogui.click(x=537, y=555)
            pyautogui.click(x=447, y=609)
            pyautogui.click(x=920, y=552)
            pyautogui.write(data)
            pyautogui.click(x=681, y=638)
            pyautogui.write(bonus)
            pyautogui.press("enter")
            pyautogui.click(x=754, y=707)
            pyautogui.write(str(int(bonus) - 1))
            pyautogui.press("enter")
            pyautogui.click(x=928, y=646)
            pyautogui.write("12345")
            pyautogui.scroll(-1000)
            pyautogui.scroll(-200)
            pyautogui.click(x=1048, y=540)
            if estado_civil == "solteiro":
                pyautogui.click(x=924, y=582)
            elif estado_civil == "casado":
                pyautogui.click(x=926, y=619)
            pyautogui.click(x=764, y=358)
            pyautogui.write("adm")
            pyautogui.click(x=422, y=488)
            pyautogui.scroll(-1000)
            if categoria == "carro":
                pyautogui.click(x=337, y=280)
            elif categoria == "moto":
                pyautogui.click(x=426, y=246)
            pyautogui.click(x=442, y=364)
            pyautogui.write(placa)
            pyautogui.click(x=797, y=279)
            time.sleep(5)
            pyautogui.scroll(-1000)
            pyautogui.scroll(-700)
            pyautogui.click(x=708, y=334)
            pyautogui.click(x=506, y=457)
            pyautogui.click(x=1077, y=334)
            pyautogui.click(x=919, y=453)
            pyautogui.click(x=752, y=407)
            pyautogui.click(x=399, y=565)
            pyautogui.click(x=535, y=478)
            pyautogui.click(x=393, y=548)
            pyautogui.click(x=394, y=545)
            pyautogui.write("500")
            pyautogui.click(x=900, y=545)
            pyautogui.write("10")
            pyautogui.click(x=569, y=638)
            pyautogui.click(x=345, y=540)
            pyautogui.click(x=851, y=636)
            pyautogui.click(x=856, y=615)
            pyautogui.scroll(-1000)
            pyautogui.scroll(-200)
            pyautogui.click(x=1070, y=200)
            if categoria == "carro":
                pyautogui.click(x=604, y=360)
                
            elif categoria == "moto":
                pyautogui.click(x=379, y=330)

        elif congenere == "yellum":
            pyautogui.click(x=502, y=410)
        elif congenere == "porto":
            pyautogui.click(x=548, y=441)
        elif congenere == "aliro":
            pyautogui.write("aliro")
            pyautogui.click(x=522, y=584)
        elif congenere == "tokio":
            pyautogui.write("tokio")
            pyautogui.click(x=522, y=584)
        elif congenere == "hdi":
            pyautogui.write("hdi")
            pyautogui.click(x=522, y=584)
        elif congenere == "bradesco":
            pyautogui.write("bradesco")
            pyautogui.click(x=522, y=584)
        elif congenere == "azul":
            pyautogui.write("azul")
            pyautogui.click(x=522, y=584)
        elif congenere == "darwin":
            pyautogui.write("darwin")
            pyautogui.click(x=522, y=584)
        elif congenere == "justos":
            pyautogui.write("justos")
            pyautogui.click(x=522, y=584)
        elif congenere == "suhai":
            pyautogui.write("suhai")
            pyautogui.click(x=522, y=584)
        elif congenere == "zurich":
            pyautogui.write("zurich")
            pyautogui.click(x=522, y=584)

        


        

        
        
        
            
            







        
        



