import psutil
import time
import os

def formatar_velocidade(bytes_val):
    """Converte bytes para uma unidade legível (kB ou MB)."""
    kb = bytes_val / 1024
    if kb > 1024:
        return f"{kb / 1024:.2f} MB/s"
    return f"{kb:.2f} kB/s"

print("--- Monitor de Rede em Tempo Real ---")
print("Pressione Ctrl+C para encerrar.\n")

try:
    # 1. Primeira leitura (ponto A)
    dados_antigos = psutil.net_io_counters()
    
    while True:
        time.sleep(1) # Intervalo de 1 segundo para o cálculo
        
        # 2. Segunda leitura (ponto B)
        dados_atuais = psutil.net_io_counters()
        
        # 3. Cálculo da diferença (Delta)
        download_velocidade = dados_atuais.bytes_recv - dados_antigos.bytes_recv
        upload_velocidade = dados_atuais.bytes_sent - dados_antigos.bytes_sent
        
        # Exibição formatada
        print(f"Download: {formatar_velocidade(download_velocidade)} | "
              f"Upload: {formatar_velocidade(upload_velocidade)}")
        
        # 4. Atualiza a 'foto antiga' para a próxima comparação
        dados_antigos = dados_atuais

except KeyboardInterrupt:
    print("\nMonitoramento de rede encerrado.")