import requests
import json
import threading
import time




def atualizar_valores():
     url = 'https://www.bitstamp.net/api/v2/ticker/btcusd/'
     resposta = requests.get(url)
     informacao = resposta.json()
     valor_real = informacao['last']
     valor_alto = informacao['high']
     valor_baixo = informacao['low']
     valor_porcentangem = informacao['percent_change_24']
     
     print(F'ULTIMO VALOR DO BITCOIN:{valor_real}\n MAIOR VALOR REGISTRADO:{valor_alto}\n MENOR VALOR REGISTRADO:{valor_baixo}\n Porcentagem de aumento ou queda:{valor_porcentangem}')
     time.sleep(3)
     

t = threading.Thread(target=atualizar_valores())
t.start()


while True:
    print('SISTEMA RODANDO ')
    t = threading.Thread(target=atualizar_valores())
    t.start()

    time.sleep(15)