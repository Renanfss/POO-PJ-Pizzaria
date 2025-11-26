import functools #Permite criar decorators
from datetime import datetime 


def monitorar_forno(func):
    '''
    Função com decorator para simular o processo de assar pizza.
    '''
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        hora = datetime.now().strftime("%H:%M:%S")
        print(f"[{hora}] 🔥 FORNO ACESO: Iniciando preparo...")
        resultado = await func(*args, **kwargs)
        print(f"[{hora}] ✅ FORNO LIBERADO: Sua pizza está pronta!")
        return resultado
    return wrapper

def caixa_de_comandas(numero_inicial=100):
    '''
    Função com closure para gerar números de comanda sequenciais.
    '''
    contador = numero_inicial
    def pegar_proxima_comanda():
        nonlocal contador
        contador += 1
        return contador
    return pegar_proxima_comanda