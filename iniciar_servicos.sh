#!/bin/bash
"""
Script para iniciar ambos os serviços em paralelo
"""

echo "Iniciando Servidor FTP BER..."

# Criar diretório de logs se não existir
mkdir -p logs

# Função para cleanup ao sair
cleanup() {
    echo "Parando serviços..."
    kill $PID_FTP $PID_ATUALIZADOR 2>/dev/null
    wait
    echo "Serviços finalizados"
    exit 0
}

# Configurar trap para Ctrl+C
trap cleanup SIGINT SIGTERM

# Iniciar servidor FTP em background
echo "Iniciando servidor FTP (porta 2121)..."
python3 servidor_ftp.py > logs/servidor_ftp.log 2>&1 &
PID_FTP=$!

# Aguardar um pouco para o servidor FTP inicializar
sleep 2

# Iniciar atualizador em background
echo "Iniciando atualizador de arquivos..."
python3 atualizador.py > logs/atualizador.log 2>&1 &
PID_ATUALIZADOR=$!

echo ""
echo "=== Serviços iniciados ==="
echo "Servidor FTP: PID $PID_FTP (porta 2121)"
echo "Atualizador: PID $PID_ATUALIZADOR"
echo ""
echo "Logs disponíveis em:"
echo "  - logs/servidor_ftp.log"
echo "  - logs/atualizador.log"
echo ""
echo "Acesso FTP:"
echo "  - Host: localhost ou seu_ip"
echo "  - Porta: 2121" 
echo "  - Usuário: anonymous (somente leitura)"
echo "  - Usuário: admin/admin123 (acesso completo)"
echo ""
echo "Pressione Ctrl+C para parar todos os serviços"

# Aguardar indefinidamente
wait
