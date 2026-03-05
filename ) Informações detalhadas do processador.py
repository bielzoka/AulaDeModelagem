import psutil
import platform
import cpuinfo

def obter_info_processador():
    print("--- Informações Detalhadas do Processador ---")
    
    # 1. Nome e Modelo (usando py-cpuinfo)
    info_cpu = cpuinfo.get_cpu_info()
    modelo = info_cpu.get('brand_raw', "Não identificado")
    arquitetura = info_cpu.get('arch', "Desconhecida")

    # 2. Núcleos Físicos vs Lógicos
    nucleos_fisicos = psutil.cpu_count(logical=False)
    nucleos_logicos = psutil.cpu_count(logical=True)

    # 3. Frequência
    freq = psutil.cpu_freq()
    freq_max = freq.max / 1000 if freq else 0 # Converte MHz para GHz

    # 4. Tentativa de obter Número de Série / ProcessorID
    # Nota: No Windows, usamos o registro; no Linux, o arquivo /proc/cpuinfo
    serial = info_cpu.get('processor_id', None)

    # Exibição Organizada
    print(f"Modelo: {modelo}")
    print(f"Arquitetura: {arquitetura}")
    print("-" * 40)
    print(f"Núcleos Físicos: {nucleos_fisicos}")
    print(f"Núcleos Lógicos (Threads): {nucleos_logicos}")
    print(f"Frequência Máxima: {freq_max:.2f} GHz")
    print("-" * 40)

    # Lógica do Número de Série (Gancho Didático)
    if serial:
        print(f"ID do Processador (Serial): {serial}")
    else:
        print("Número de Série: Não foi possível obter.")
        print("Motivo: Restrições de segurança do SO ou hardware sem suporte a serialização via software.")

if __name__ == "__main__":
    obter_info_processador()