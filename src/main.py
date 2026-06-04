import sys
import os

# Garante que o diretório raiz esteja no path ANTES dos imports locais
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication
from src.core.config import AppConfig
from src.services.clipboard import WaylandClipboardService
from src.ui.popup import TranslationPopup

def main():
    # Inicializa configurações
    config = AppConfig()
    
    # Inicializa serviço de área de transferência
    clipboard = WaylandClipboardService()
    text = clipboard.get_primary_selection()
    
    # Se não houver texto, encerra silenciosamente ou mostra erro rápido
    # Para ser versátil, vamos apenas encerrar se não houver seleção
    if not text:
        print("Nenhum texto selecionado na Primary Selection.")
        return

    # Inicializa a aplicação Qt
    app = QApplication(sys.argv)
    
    # Cria e exibe o popup
    popup = TranslationPopup(text, config)
    popup.show()
    
    # Executa o loop da aplicação
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
