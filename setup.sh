#!/bin/bash
"""
Script de inicialização - Instala dependências e inicia os serviços
"""

echo "=== Configurando Servidor FTP BER ==="

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "Erro: Python3 não está instalado"
    exit 1
fi

# Instalar dependência
echo "Instalando pyftpdlib..."
pip3 install pyftpdlib

# Dar permissões de execução
chmod +x servidor_ftp.py
chmod +x atualizador.py

echo ""
echo "=== Configuração concluída ==="
echo ""
echo "Para iniciar os serviços:"
echo "1. Terminal 1: python3 servidor_ftp.py"
echo "2. Terminal 2: python3 atualizador.py"
echo ""
echo "Ou use o script de inicialização:"
echo "./iniciar_servicos.sh"
