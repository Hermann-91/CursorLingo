import os
import subprocess
import time
from typing import Optional
from src.core.interfaces import IClipboard

class WaylandClipboardService(IClipboard):
    """Implementação de captura de seleção primária para Wayland usando wl-clipboard e tmux."""
    
    def get_primary_selection(self) -> Optional[str]:
        """
        Obtém o texto da seleção recente do tmux ou da seleção primária do Wayland.
        Retorna None se houver erro ou se não houver texto.
        """
        try:
            # 1. Se houver seleção recente feita no tmux (últimos 15 segundos), prioriza ela
            tmux_file = "/tmp/tmux-selection.txt"
            if os.path.exists(tmux_file):
                mtime = os.path.getmtime(tmux_file)
                if time.time() - mtime < 15:
                    with open(tmux_file, "r", encoding="utf-8") as f:
                        text = f.read().strip()
                    try:
                        os.remove(tmux_file)
                    except OSError:
                        pass
                    if text:
                        return text

            # 2. Caso contrário, lê a seleção primária nativa do sistema (Navegador, PDFs, etc.)
            result = subprocess.run(
                ["wl-paste", "-p"],
                capture_output=True,
                text=True,
                check=True
            )
            text = result.stdout.strip()
            if text:
                return text
            
            # Se a primária estiver vazia, tenta a área de transferência padrão
            result_clip = subprocess.run(
                ["wl-paste"],
                capture_output=True,
                text=True,
                check=True
            )
            text_clip = result_clip.stdout.strip()
            return text_clip if text_clip else None
        except (subprocess.CalledProcessError, FileNotFoundError):
            # FileNotFoundError ocorre se 'wl-paste' não estiver instalado
            return None
