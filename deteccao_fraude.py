import random
import time

def gerar_clientes():
    clientes = []
    c = random.randint(0, 100000)
    
    for i in range(c):
        lista_cliente = []
        clientes.append(lista_cliente)
        
    return clientes

def gerar_transacoes(clientes):
    for cliente in clientes:
        lista_transacoes = [] 
        
        t = random.randint(0, 1000)
        
        for i in range (t):
            v = round(random.uniform(0.0, 20000.00), 2)
            lista_transacoes.append(v)
            
            cliente.append(lista_transacoes)

    return clientes


def analisar_transacoes(clientes):
    resultados = []

    for cliente in clientes:
        transacoes_validas = []
        contador = 0

        for transacao in cliente[0]:

            if transacao <= 0:
                continue

            if transacao > 10000:
                print(f"Fraude detectada no cliente! Sistema interrompido por segurança. Valor encontrado: R$ {transacao}")
                break

            transacoes_validas.append(transacao)
            contador += 1

        resultados.append((contador, transacoes_validas))

    return resultados


def imprimir_transacoes(resultados, tempo):
    for i, (contador, transacoes) in enumerate(resultados):
        print(f"\nCliente {i+1}")
        print(f"Quantidade de transações válidas: {contador}")
        print("Transações válidas:", transacoes)

    print(f"\nTempo de execução: {tempo:.6f} segundos")


def main():
    inicio = time.perf_counter()

    clientes = gerar_clientes()
    clientes = gerar_transacoes(clientes)
    resultados = analisar_transacoes(clientes)

    fim = time.perf_counter()

    imprimir_transacoes(resultados, fim - inicio)

def main():
    inicio = time.perf_counter()

    clientes = gerar_clientes()
    clientes = gerar_transacoes(clientes)
    resultados = analisar_transacoes(clientes)
    analise_clientes = analisar_transacoes(clientes)

    conta_transaçoes(analise_clientes)

    fim = time.perf_counter()

    imprimir_transacoes(resultados, fim - inicio)

main()
