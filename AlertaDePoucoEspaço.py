import psutil

def monitor_disco_critico():
    print("--- Alerta de Pouco Espaço em Disco ---")
    
    # Requisito: Limite lido do usuário
    try:
        limite_alerta = float(input("Exibir partições com menos de quantos % livres? "))
    except ValueError:
        print("Entrada inválida. Usando padrão de 10%.")
        limite_alerta = 10.0

    print(f"\nVerificando partições com menos de {limite_alerta}% de espaço livre...\n")
    
    particoes = psutil.disk_partitions()
    encontrou_critico = False

    for particao in particoes:
        try:
            uso = psutil.disk_usage(particao.mountpoint)
            
            # Calculando a porcentagem de espaço LIVRE
            porcentagem_livre = 100 - uso.percent
            
            # Requisito: Mostrar apenas as partições "críticas"
            if porcentagem_livre < limite_alerta:
                encontrou_critico = True
                total_gb = uso.total / (1024**3)
                livre_gb = uso.free / (1024**3)
                
                print(f"⚠️  ALERTA CRÍTICO: Partição {particao.mountpoint}")
                print(f"   Espaço Livre: {porcentagem_livre:.1f}% ({livre_gb:.2f} GB de {total_gb:.2f} GB)")
                print("-" * 40)
                
        except PermissionError:
            continue  # Ignora partições do sistema sem acesso
        except Exception:
            continue

    if not encontrou_critico:
        print("✅ Tudo limpo! Nenhuma partição atingiu o nível crítico.")

if __name__ == "__main__":
    monitor_disco_critico()