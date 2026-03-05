import psutil
import time

def monitorar_memoria():
    print("--- Monitor de RAM com Alerta ---")
    
    # Requisito: Ler o limite do usuário
    try:
        limite = float(input("Defina o limite de uso para o alerta (ex: 80): "))
    except ValueError:
        print("Entrada inválida! Usando padrão de 80%.")
        limite = 80.0

    print(f"\nMonitoramento iniciado (Limite: {limite}%)...")
    print("Pressione Ctrl+C para interromper.\n")

    try:
        while True:
            memoria = psutil.virtual_memory()
            uso_atual = memoria.percent
            
            # Cálculo de valores para exibição
            total_gb = memoria.total / (1024**3)
            usado_gb = memoria.used / (1024**3)

            # Exibição organizada
            status = f"Uso: {uso_atual}% | {usado_gb:.2f}GB de {total_gb:.2f}GB"
            print(status)

            # Requisito: Exibir mensagem de alerta
            if uso_atual > limite:
                print(f"⚠️  ALERTA: Uso de RAM crítico! ({uso_atual}% > {limite}%)")
                # Dica: O caractere '\a' faz um som de 'beep' no sistema em alguns terminais
                print("\a") 

            print("-" * 40)
            time.sleep(2)

    except KeyboardInterrupt:
        print("\nMonitoramento encerrado pelo usuário.")

if __name__ == "__main__":
    monitorar_memoria()