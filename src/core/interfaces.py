from abc import ABC, abstractmethod
from typing import Optional

class IClipboard(ABC):
    """Interface para serviço de captura de área de transferência."""
    
    @abstractmethod
    def get_primary_selection(self) -> Optional[str]:
        """Captura o texto selecionado (Primary Selection)."""
        pass

class ITranslator(ABC):
    """Interface para serviço de tradução."""
    
    @abstractmethod
    def translate(self, text: str, src: str = "auto", dest: str = "pt") -> str:
        """Traduz o texto do idioma de origem para o destino."""
        pass
