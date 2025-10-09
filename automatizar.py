import pyautogui as aut

import pyautogui
import time
resposta = pyautogui.confirm("Deseja abrir o YouTube?", buttons=["Sim", "Não"])

if resposta == "Sim":
    aut.press('win')
    time.sleep(1)
    # aut.write('google chrome') Digita como se fosse no teclado.
    # aut.press('enter') Digita como se fosse no teclado.
    time.sleep(2)
    aut.click(x=305, y=70)  # Ajuste x, y conforme sua tela
    time.sleep(1.5)
    aut.write('https://www.youtube.com')
    aut.press('enter')
    aut.sleep(3)
    aut.click(x=600, y=325)
    aut.sleep(2)
    aut.click(363,107)
    aut.write('doglassola')
    aut.press('enter')
    aut.sleep(2)
    aut.click(316,284)
    aut.sleep(2)
    aut.click(294,929)
else:
    aut.alert("Operação cancelada.")


