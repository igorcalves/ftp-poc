#!/usr/bin/env python3
"""
Servidor FTP simples para distribuir arquivos .ber
"""

import os
import sys
from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer

def criar_servidor_ftp():
    """Cria e configura o servidor FTP"""
    
    # Diretório raiz do FTP - será a raiz do sistema de arquivos
    base_dir = os.path.dirname(__file__)
    ftp_root = os.path.join(base_dir, 'ftp_root')
    
    # Criar estrutura de diretórios /usr/tdc/ntcip/data dentro do FTP
    data_path = os.path.join(ftp_root, 'usr', 'tdc', 'ntcip', 'data')
    
    if not os.path.exists(data_path):
        os.makedirs(data_path, exist_ok=True)
        print(f"Estrutura de diretórios criada: {data_path}")
    
    if not os.path.exists(ftp_root):
        os.makedirs(ftp_root, exist_ok=True)
    
    # Configurar autorização
    authorizer = DummyAuthorizer()
    
    # Usuário anônimo com acesso de leitura
    authorizer.add_anonymous(ftp_root, perm='elr')
    
    # Usuário admin com acesso completo (para testes)
    authorizer.add_user('admin', 'admin123', ftp_root, perm='elradfmwMT')
    
    # Configurar handler
    handler = FTPHandler
    handler.authorizer = authorizer
    
    # Banner personalizado
    handler.banner = "Servidor FTP - Arquivos BER disponíveis"
    
    # Configurar servidor
    address = ('0.0.0.0', 2121)  # Porta 2121 para evitar conflitos
    server = FTPServer(address, handler)
    
    # Configurações adicionais
    server.max_cons = 256
    server.max_cons_per_ip = 5
    
    print(f"Servidor FTP iniciado em {address[0]}:{address[1]}")
    print(f"Diretório raiz: {ftp_root}")
    print("Usuários disponíveis:")
    print("  - anonymous (somente leitura)")
    print("  - admin/admin123 (acesso completo)")
    print("\nPressione Ctrl+C para parar o servidor")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor FTP interrompido")
        server.close_all()

if __name__ == '__main__':
    try:
        criar_servidor_ftp()
    except ImportError:
        print("Erro: pyftpdlib não está instalado")
        print("Execute: pip install pyftpdlib")
        sys.exit(1)
    except Exception as e:
        print(f"Erro ao iniciar servidor: {e}")
        sys.exit(1)
