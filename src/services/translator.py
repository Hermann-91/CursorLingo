import html
import requests
from bs4 import BeautifulSoup
from deep_translator import MyMemoryTranslator
from src.core.interfaces import ITranslator

class GoogleTranslatorService(ITranslator):
    """Implementação de tradução resiliente com suporte a Google Translate e fallback."""

    def _translate_google(self, text: str, src: str = "auto", dest: str = "pt") -> str:
        """Executa a tradução via Google Translate com headers de navegador."""
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
            )
        }
        params = {"sl": src, "tl": dest, "q": text}
        response = requests.get(
            "https://translate.google.com/m",
            params=params,
            headers=headers,
            timeout=5
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        container = soup.find("div", {"class": "result-container"}) or soup.find("div", {"class": "t0"})
        
        if container:
            translated_text = html.unescape(container.text.strip())
            if "Error 500" in translated_text or "Server Error" in translated_text:
                raise RuntimeError("Resposta de erro recebida do Google.")
            return translated_text
        raise ValueError("Elemento de tradução não encontrado na resposta.")

    def _translate_mymemory(self, text: str, src: str = "auto", dest: str = "pt") -> str:
        """Fallback usando MyMemoryTranslator quando o Google estiver indisponível."""
        src_lang = "english" if src == "auto" else src
        dest_lang = "portuguese" if dest in ["pt", "pt-BR", "pt-PT"] else dest
        return MyMemoryTranslator(source=src_lang, target=dest_lang).translate(text)
    
    def translate(self, text: str, src: str = "auto", dest: str = "pt") -> str:
        """
        Traduz o texto usando o Google Translate com fallback automático para MyMemory.
        """
        if not text or not text.strip():
            return ""
            
        try:
            return self._translate_google(text, src=src, dest=dest)
        except Exception:
            try:
                return self._translate_mymemory(text, src=src, dest=dest)
            except Exception as e:
                return f"Erro: {str(e)}"
