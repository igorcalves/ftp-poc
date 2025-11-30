#!/usr/bin/env python3
"""
Teste rápido do sistema - Demonstra o funcionamento
"""

import os
import time
from datetime import datetime, timedelta

def testar_timestamp():
    """Demonstra como funciona o cálculo do timestamp"""
    print("=== Teste do Sistema de Timestamp ===")
    
    agora = datetime.now()
    futuro = agora + timedelta(minutes=5)
    timestamp_futuro = int(futuro.timestamp())
    
    print(f"Timestamp atual: {int(agora.timestamp())} ({agora.strftime('%Y-%m-%d %H:%M:%S')})")
    print(f"Timestamp +5min: {timestamp_futuro} ({futuro.strftime('%Y-%m-%d %H:%M:%S')})")
    print(f"Nome do arquivo: 1-{timestamp_futuro}.ber")
    print()

def verificar_arquivos():
    """Verifica estrutura de arquivos"""
    print("=== Verificação dos Arquivos ===")
    
    base_dir = os.path.dirname(__file__)
    arquivos = [
        'servidor_ftp.py',
        'atualizador.py', 
        'setup.sh',
        'iniciar_servicos.sh',
        '1-1753199100.ber'
    ]
    
    for arquivo in arquivos:
        caminho = os.path.join(base_dir, arquivo)
        if os.path.exists(caminho):
            size = os.path.getsize(caminho)
            print(f"✓ {arquivo} ({size} bytes)")
        else:
            print(f"✗ {arquivo} - NÃO ENCONTRADO")
    
    # Verificar estrutura de diretórios FTP
    base_dir = os.path.dirname(__file__)
    ftp_root = os.path.join(base_dir, 'ftp_root')
    ftp_data_dir = os.path.join(ftp_root, 'usr', 'tdc', 'ntcip', 'data')
    
    if os.path.exists(ftp_data_dir):
        print(f"✓ Diretório FTP (dados): {ftp_data_dir}")
        try:
            arquivos_ftp = os.listdir(ftp_data_dir)
            print(f"  Arquivos no FTP: {len(arquivos_ftp)}")
            for arquivo in arquivos_ftp:
                print(f"    - {arquivo}")
        except PermissionError:
            print("  Sem permissão para listar arquivos")
    else:
        print("? Estrutura FTP será criada ao executar")
    
    if os.path.exists(ftp_root):
        print(f"✓ Diretório FTP (raiz): {ftp_root}")
        # Mostrar estrutura de pastas
        for root, dirs, files in os.walk(ftp_root):
            level = root.replace(ftp_root, '').count(os.sep)
            indent = ' ' * 2 * level
            print(f"{indent}{os.path.basename(root)}/")
    else:
        print("? Diretório FTP raiz será criado ao executar")
    print()

def mostrar_instrucoes():
    """Mostra as instruções de uso"""
    print("=== Como Usar o Sistema ===")
    print()
    print("OPÇÃO 1 - Inicialização automática:")
    print("  ./iniciar_servicos.sh")
    print()
    print("OPÇÃO 2 - Inicialização manual (2 terminais):")
    print("  Terminal 1: python3 servidor_ftp.py")
    print("  Terminal 2: python3 atualizador.py")
    print()
    print("=== Informações do Servidor ===")
    print("Porta FTP: 2121")
    print("Usuários:")
    print("  - anonymous (somente leitura)")
    print("  - admin/admin123 (acesso completo)")
    print()
    print("=== Funcionamento ===")
    print("1. Servidor FTP fica disponível na porta 2121")
    print("2. A cada 10 segundos, novo arquivo é copiado com timestamp +5min")
    print("3. Arquivos ficam em: /usr/tdc/ntcip/data/ (dentro do FTP)")
    print("4. Arquivos antigos (>1h) são automaticamente removidos")
    print("5. Logs são salvos em logs/")
    print()
    print("=== Estrutura no FTP ===")
    print("Quando conectar, navegue para: /usr/tdc/ntcip/data/")
    print("Lá estarão os arquivos .ber atualizados")
    print()

if __name__ == '__main__':
    testar_timestamp()
    verificar_arquivos() 
    mostrar_instrucoes()
