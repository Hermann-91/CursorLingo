import subprocess
from typing import Optional
from src.core.interfaces import IClipboard

class WaylandClipboardService(IClipboard):
    """Implementação de captura de seleção primária para Wayland usando wl-clipboard."""
    
    def get_primary_selection(self) -> Optional[str]:
        """
        Executa 'wl-paste -p' para obter o texto da seleção primária.
        Retorna None se houver erro ou se não houver texto.
        """
        try:
            # Executa o comando wl-paste com a flag -p (primary selection)
            result = subprocess.run(
                ["wl-paste", "-p"],
                capture_output=True,
                text=True,
                check=True
            )
            text = result.stdout.strip()
            return text if text else None
        except (subprocess.CalledProcessError, FileNotFoundError):
            # FileNotFoundError ocorre se 'wl-paste' não estiver instalado
            return None
