#!/usr/bin/env python3
"""
Atualizador de arquivos BER - Copia arquivo a cada 30 segundos 
com timestamp 5 minutos à frente
"""

import os
import time
import shutil
import signal
import sys
from datetime import datetime, timedelta

class AtualizadorBER:
    def __init__(self):
        self.diretorio_base = os.path.dirname(__file__)
        self.arquivo_original = os.path.join(self.diretorio_base, '1-1753199100.ber')
        
        # Diretório onde os arquivos ficam disponíveis no FTP
        # Será dentro da estrutura ftp_root/usr/tdc/ntcip/data
        ftp_root = os.path.join(self.diretorio_base, 'ftp_root')
        self.diretorio_ftp = os.path.join(ftp_root, 'usr', 'tdc', 'ntcip', 'data')
        self.executando = True
        
        # Criar estrutura de diretórios se não existir
        if not os.path.exists(self.diretorio_ftp):
            os.makedirs(self.diretorio_ftp, exist_ok=True)
            print(f"Estrutura de diretórios criada: {self.diretorio_ftp}")
            
        # Configurar handler para Ctrl+C
        signal.signal(signal.SIGINT, self.parar)
        signal.signal(signal.SIGTERM, self.parar)
    
    def parar(self, signum, frame):
        """Para o atualizador graciosamente"""
        print("\nParando atualizador...")
        self.executando = False
    
    def calcular_timestamp_futuro(self, minutos=5):
        """Calcula timestamp 5 minutos à frente"""
        agora = datetime.now()
        futuro = agora + timedelta(minutes=minutos)
        return int(futuro.timestamp())
    
    def gerar_nome_arquivo(self):
        """Gera nome do arquivo com timestamp futuro"""
        timestamp_futuro = self.calcular_timestamp_futuro()
        return f"1-{timestamp_futuro}.ber"
    
    def copiar_arquivo(self):
        """Copia arquivo original com novo nome no diretório FTP"""
        try:
            if not os.path.exists(self.arquivo_original):
                print(f"Erro: Arquivo original não encontrado: {self.arquivo_original}")
                return False
            
            nome_novo = self.gerar_nome_arquivo()
            caminho_destino = os.path.join(self.diretorio_ftp, nome_novo)
            
            # Copiar arquivo
            shutil.copy2(self.arquivo_original, caminho_destino)
            
            # Log da operação
            timestamp_legivel = datetime.fromtimestamp(
                self.calcular_timestamp_futuro()
            ).strftime('%Y-%m-%d %H:%M:%S')
            
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "
                  f"Arquivo copiado: {nome_novo} "
                  f"(timestamp representa: {timestamp_legivel})")
            
            return True
            
        except Exception as e:
            print(f"Erro ao copiar arquivo: {e}")
            return False
    
    def limpar_arquivos_antigos(self):
        """Remove arquivos mais antigos que 1 hora para não acumular"""
        try:
            agora = time.time()
            for arquivo in os.listdir(self.diretorio_ftp):
                if arquivo.endswith('.ber') and arquivo.startswith('1-'):
                    caminho = os.path.join(self.diretorio_ftp, arquivo)
                    idade = agora - os.path.getmtime(caminho)
                    
                    # Remove arquivos com mais de 1 hora (3600 segundos)
                    if idade > 3600:
                        os.remove(caminho)
                        print(f"Arquivo antigo removido: {arquivo}")
                        
        except Exception as e:
            print(f"Erro ao limpar arquivos antigos: {e}")
    
    def executar(self):
        """Loop principal - executa a cada 30 segundos"""
        print("Atualizador BER iniciado")
        print(f"Arquivo original: {self.arquivo_original}")
        print(f"Diretório FTP: {self.diretorio_ftp}")
        print("Atualizando a cada 10 segundos...")
        print("Pressione Ctrl+C para parar\n")
        
        contador = 0
        while self.executando:
            try:
                # Copiar arquivo com timestamp futuro
                if self.copiar_arquivo():
                    contador += 1
                
                # A cada 30 iterações (5 minutos), limpar arquivos antigos
                if contador % 30 == 0:
                    self.limpar_arquivos_antigos()
                
                # Aguardar 10 segundos
                for _ in range(10):
                    if not self.executando:
                        break
                    time.sleep(1)
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Erro no loop principal: {e}")
                time.sleep(5)  # Aguardar um pouco antes de tentar novamente
        
        print("Atualizador finalizado")

if __name__ == '__main__':
    atualizador = AtualizadorBER()
    atualizador.executar()
