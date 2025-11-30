#!/bin/bash
"""
Script para configurar o diretório /usr/tdc/ntcip/data com permissões adequadas
"""

echo "=== Configurando diretório para FTP ==="

# Criar diretório com sudo se necessário
if [ ! -d "/usr/tdc/ntcip/data" ]; then
    echo "Criando diretório /usr/tdc/ntcip/data..."
    sudo mkdir -p /usr/tdc/ntcip/data
    
    if [ $? -eq 0 ]; then
        echo "✓ Diretório criado com sucesso"
    else
        echo "✗ Erro ao criar diretório"
        exit 1
    fi
else
    echo "✓ Diretório já existe"
fi

# Configurar permissões
echo "Configurando permissões..."
sudo chmod 755 /usr/tdc/ntcip/data
sudo chown $USER:$USER /usr/tdc/ntcip/data

if [ $? -eq 0 ]; then
    echo "✓ Permissões configuradas"
else
    echo "✗ Erro ao configurar permissões"
    exit 1
fi

# Verificar configuração
echo ""
echo "=== Status do diretório ==="
ls -la /usr/tdc/ntcip/data
echo ""

echo "=== Configuração concluída ==="
echo "Agora você pode executar os serviços normalmente"
echo "Os arquivos .ber ficarão disponíveis em: /usr/tdc/ntcip/data"
echo ""
echo "Para iniciar os serviços:"
echo "./iniciar_servicos.sh"
