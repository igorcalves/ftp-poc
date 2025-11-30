#!/bin/bash
"""
Script de limpeza - Remove diretórios antigos se existirem
"""

echo "=== Limpeza de Configuração Anterior ==="

# Remover diretório /usr/tdc/ntcip/data se foi criado anteriormente
if [ -d "/usr/tdc/ntcip/data" ]; then
    echo "Removendo diretório anterior /usr/tdc/ntcip/data..."
    sudo rm -rf /usr/tdc/ntcip/data
    sudo rm -rf /usr/tdc/ntcip  # Remove se vazio
    sudo rm -rf /usr/tdc       # Remove se vazio
    echo "✓ Diretório removido"
else
    echo "✓ Nenhum diretório anterior encontrado"
fi

echo ""
echo "=== Nova Estrutura ==="
echo "Agora os arquivos ficarão dentro da estrutura do FTP:"
echo "  FTP raiz: ./ftp_root/"
echo "  Arquivos: ./ftp_root/usr/tdc/ntcip/data/"
echo ""
echo "Para iniciar os serviços:"
echo "./iniciar_servicos.sh"
