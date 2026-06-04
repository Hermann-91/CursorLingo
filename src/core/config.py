from dataclasses import dataclass

@dataclass
class AppConfig:
    """Configurações globais do aplicativo."""
    source_lang: str = "auto"
    target_lang: str = "pt"
    max_width: int = 400
    loading_text: str = "Traduzindo..."
    error_text: str = "Erro na tradução ou conexão."
    no_text_error: str = "Nenhum texto selecionado."
    font_family: str = "Arial"
    font_size: int = 12
