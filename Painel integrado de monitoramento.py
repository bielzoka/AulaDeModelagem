import psutil
import time
import os
from datetime import datetime

def formatar_gb(bytes_val):
    return bytes_val / (1024**3)

def formatar_rede(bytes_val):
    kb = bytes_val / 1024
    if kb > 1024:
        return f"{kb / 1024:.2f} MB/s"
    return f"{kb:.2f} kB/s"

def exibir_painel():
    print("Iniciando Painel Integrado... (Pressione Ctrl+C para sair)")
    
    # Primeira leitura de rede para o cálculo de variação
    dados_rede_antigos = psutil.net_io_counters()
    
    try:
        while True:
            # --- COLETA DE DADOS ---
            # 1. CPU (Aguardando 1 segundo para precisão)
            uso_cpu = psutil.cpu_percent(interval=1)
            
            # 2. RAM
            memoria = psutil.virtual_memory()
            ram_percent = memoria.percent
            ram_usada_mb = memoria.used / (1024**2)

            # 3. Disco (Partição Principal)
            # No Windows usamos 'C:', no Linux/Mac usamos '/'
            caminho_disco = 'C:\\' if os.name == 'nt' else '/'
            disco = psutil.disk_usage(caminho_disco)
            disco_livre_gb = disco.free / (1024**3)

            # 4. Rede (Cálculo de Velocidade)
            dados_rede_atuais = psutil.net_io_counters()
            dl_vel = dados_rede_atuais.bytes_recv - dados_rede_antigos.bytes_recv
            ul_vel = dados_rede_atuais.bytes_sent - dados_rede_antigos.bytes_sent
            dados_rede_antigos = dados_rede_atuais

            # --- EXIBIÇÃO ---
            # Limpa a tela (cls para Windows, clear para Linux/Mac)
            os.system('cls' if os.name == 'nt' else 'clear')

            print("="*45)
            print(f" PAINEL DE MONITORAMENTO - {datetime.now().strftime('%H:%M:%S')} ")
            print("="*45)
            
            print(f"💻 CPU       : {uso_cpu:>6}% [Média Total]")
            print(f"🧠 RAM       : {ram_percent:>6}% ({ram_usada_mb:.0f} MB usados)")
            print(f"💽 DISCO ({caminho_disco}): {disco_livre_gb:>6.2f} GB Livres")
            print("-" * 45)
            print(f"📥 DOWNLOAD  : {formatar_rede(dl_vel)}")
            print(f"📤 UPLOAD    : {formatar_rede(ul_vel)}")
            print("="*45)
            print("Atualizando a cada 2 segundos...")

            # Como o cpu_percent já levou 1s, esperamos apenas mais 1s
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nPainel encerrado com sucesso.")
    except Exception as e:
        print(f"\nErro no monitoramento: {e}")

if __name__ == "__main__":
    exibir_painel()