import sys
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QApplication
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QPoint, QEvent
from PyQt6.QtGui import QCursor, QFont
from src.core.config import AppConfig
from src.services.translator import GoogleTranslatorService

class TranslationWorker(QThread):
    """Worker thread para realizar a tradução sem travar a UI."""
    finished = pyqtSignal(str)

    def __init__(self, text: str, config: AppConfig):
        super().__init__()
        self.text = text
        self.config = config
        self.translator = GoogleTranslatorService()

    def run(self):
        result = self.translator.translate(
            self.text, 
            src=self.config.source_lang, 
            dest=self.config.target_lang
        )
        self.finished.emit(result)

class TranslationPopup(QWidget):
    """Janela popup estilizada para exibir a tradução."""
    
    def __init__(self, text: str, config: AppConfig):
        super().__init__()
        self.text_to_translate = text
        self.config = config
        self.init_ui()
        self.start_translation()
        
        # Garante que a janela ganhe foco ao aparecer
        self.activateWindow()
        self.raise_()

    def init_ui(self):
        # Configurações de janela: sem bordas, sempre no topo, popup
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint | 
            Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        # Layout e Estilo
        self.layout = QVBoxLayout()
        self.label = QLabel(self.config.loading_text)
        self.label.setWordWrap(True)
        self.label.setFixedWidth(self.config.max_width)
        
        # Estilização CSS
        self.label.setStyleSheet(f"""
            QLabel {{
                background-color: #2e2e2e;
                color: #ffffff;
                border: 1px solid #444444;
                border-radius: 8px;
                padding: 12px;
                font-family: {self.config.font_family};
                font-size: {self.config.font_size}pt;
            }}
        """)
        
        self.layout.addWidget(self.label)
        self.setLayout(self.layout)
        
        # Posicionamento inicial próximo ao cursor
        self.move_to_cursor()

    def move_to_cursor(self):
        cursor_pos = QCursor.pos()
        # Offset para não ficar exatamente sob a ponta da seta
        self.move(cursor_pos + QPoint(15, 15))

    def start_translation(self):
        self.worker = TranslationWorker(self.text_to_translate, self.config)
        self.worker.finished.connect(self.on_translation_finished)
        self.worker.start()

    def on_translation_finished(self, result: str):
        self.label.setText(result)
        # Ajusta o tamanho da janela conforme o conteúdo
        self.adjustSize()

    def changeEvent(self, event):
        """Detecta quando a janela perde o foco (fica inativa) e a fecha."""
        if event.type() == QEvent.Type.ActivationChange:
            if not self.isActiveWindow():
                self.close()
                QApplication.quit()
        super().changeEvent(event)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()
            QApplication.quit()
