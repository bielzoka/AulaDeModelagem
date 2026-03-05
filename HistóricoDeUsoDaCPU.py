import psutil
import time
from datetime import datetime

NOME_ARQUIVO = "cpu_log.txt"

print(f"--- Logger de CPU iniciado ---")
print(f"Salvando registros em '{NOME_ARQUIVO}' a cada 5 segundos.")
print("Pressione Ctrl+C para interromper.")

try:
    while True:
        # 1. Captura a porcentagem de uso (interval=1 para precisão)
        uso_cpu = psutil.cpu_percent(interval=1)
        
        # 2. Captura e formata a data/hora atual
        agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # 3. Prepara a linha de texto
        linha_log = f"{agora} - CPU: {uso_cpu}%\n"
        
        # 4. Salva no arquivo usando o modo "a" (append) para não apagar o anterior
        with open(NOME_ARQUIVO, "a", encoding="utf-8") as arquivo:
            arquivo.write(linha_log)
        
        # Exibe no terminal apenas para acompanhamento
        print(f"Registrado: {linha_log.strip()}")
        
        # 5. Espera o tempo restante (4s + 1s do interval do cpu_percent = 5s)
        time.sleep(4)

except KeyboardInterrupt:
    print("\nLogger encerrado. Os dados foram salvos com sucesso.")