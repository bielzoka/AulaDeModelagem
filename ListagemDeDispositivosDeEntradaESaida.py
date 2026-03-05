import psutil

# =============================================================================
# CONCEITOS DE DISPOSITIVOS DE ENTRADA E SAÍDA (E/S)
# 
# Na computação, dispositivos de E/S (Input/Output - I/O) são a ponte entre
# o processador e o mundo externo.
#
# 1. ENTRADA: Enviam dados para o PC (Teclado, Mouse, Microfone, Scanner).
# 2. SAÍDA: Recebem dados do PC para o usuário (Monitor, Impressora, Fones).
# 3. ENTRADA/SAÍDA (Mistos): Fazem ambos. Dispositivos de armazenamento como
#    HDs, SSDs e Pendrives são os exemplos mais comuns, pois o computador
#    LE (entrada) e GRAVA (saída) dados neles.
# =============================================================================

def listar_dispositivos():
    print("--- Listagem de Dispositivos de Armazenamento (E/S) ---")
    
    # Obtém todas as partições conectadas
    particoes = psutil.disk_partitions()
    
    opcoes = {}
    
    for i, particao in enumerate(particoes, 1):
        print(f"{i}. Dispositivo: {particao.device} | Montagem: {particao.mountpoint}")
        opcoes[i] = particao

    return opcoes

def detalhar_particao(particao):
    print(f"\n--- Detalhes da Partição: {particao.mountpoint} ---")
    try:
        uso = psutil.disk_usage(particao.mountpoint)
        
        # Conversão de bytes para GB
        total_gb = uso.total / (1024**3)
        usado_gb = uso.used / (1024**3)
        livre_gb = uso.free / (1024**3)

        print(f"Tipo de Sistema de Arquivos: {particao.fstype}")
        print(f"Capacidade Total: {total_gb:.2f} GB")
        print(f"Espaço em Uso: {usado_gb:.2f} GB ({uso.percent}%)")
        print(f"Espaço Disponível: {livre_gb:.2f} GB")
        
    except PermissionError:
        print("Erro: Permissão negada para acessar este dispositivo.")
    except Exception as e:
        print(f"Erro ao ler dispositivo: {e}")

if __name__ == "__main__":
    lista = listar_dispositivos()
    
    if lista:
        try:
            escolha = int(input("\nEscolha o número do dispositivo para detalhar: "))
            if escolha in lista:
                detalhar_particao(lista[escolha])
            else:
                print("Opção inválida.")
        except ValueError:
            print("Por favor, digite um número válido.")
    else:
        print("Nenhum dispositivo de armazenamento encontrado.")