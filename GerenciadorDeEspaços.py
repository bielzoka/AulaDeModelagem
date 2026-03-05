import psutil

def formatar_gb(bytes_val):
    """Converte bytes para Gigabytes para facilitar a visualização."""
    return bytes_val / (1024**3)

print("--- Gerenciador de Espaço em Disco ---")
print(f"{'Partição':<15} | {'Total':<10} | {'Usado':<10} | {'Livre':<10} | {'Uso %'}")
print("-" * 65)

# 1. Lista todas as partições (discos fixos)
particoes = psutil.disk_partitions()

for particao in particoes:
    # Filtrar apenas partições reais (ignora CD-ROMs vazios ou partições virtuais sem acesso)
    try:
        uso = psutil.disk_usage(particao.mountpoint)
        
        # Coleta dos dados solicitados
        ponto_montagem = particao.mountpoint
        total = formatar_gb(uso.total)
        usado = formatar_gb(uso.used)
        livre = formatar_gb(uso.free)
        porcentagem = uso.percent

        # Exibição formatada
        print(f"{ponto_montagem:<15} | {total:>7.2f} GB | {usado:>7.2f} GB | {livre:>7.2f} GB | {porcentagem}%")
        
    except PermissionError:
        # Algumas partições do sistema podem negar acesso à leitura de uso
        print(f"{particao.mountpoint:<15} | Acesso Negado")
        continue
    except Exception as e:
        continue

print("-" * 65)