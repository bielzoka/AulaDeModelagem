import psutil
import time
import os

def monitor_cpu():
    print("--- Monitor de CPU em Tempo Real ---")
    print("Pressione Ctrl+C para encerrar.\n")

    try:
        while True:
            # 1. Obtém o uso total (média de todos os núcleos)
            # O interval=1 já faz o programa esperar 1 segundo para medir a variação
            uso_total = psutil.cpu_percent(interval=1)

            # 2. Obtém o uso detalhado por núcleo (retorna uma lista)
            uso_por_nucleo = psutil.cpu_percent(percpu=True)

            # Limpa a tela para o monitor ficar fixo (opcional)
            # os.system('cls' if os.name == 'nt' else 'clear')

            print(f"CPU Total: {uso_total}%")
            
            # 3. Formatação da exibição dos núcleos
            print("Uso por Núcleo:")
            detalhes = []
            for i, percent in enumerate(uso_por_nucleo):
                detalhes.append(f"Núcleo {i}: {percent}%")
            
            # Exibe os núcleos em linhas de 4 para não poluir o terminal
            for j in range(0, len(detalhes), 4):
                print(" | ".join(detalhes[j:j+4]))
            
            print("-" * 50)

    except KeyboardInterrupt:
        print("\nMonitoramento de CPU encerrado.")

if __name__ == "__main__":
    monitor_cpu()