from deep_translator import GoogleTranslator
from src.core.interfaces import ITranslator

class GoogleTranslatorService(ITranslator):
    """Implementação de tradução usando a biblioteca deep-translator."""
    
    def translate(self, text: str, src: str = "auto", dest: str = "pt") -> str:
        """
        Traduz o texto usando o Google Translate.
        Caso ocorra erro, retorna uma mensagem de erro amigável.
        """
        try:
            # Se o texto for muito curto ou apenas espaços, retorna vazio
            if not text.strip():
                return ""
                
            translator = GoogleTranslator(source=src, target=dest)
            translation = translator.translate(text)
            return translation
        except Exception as e:
            # Em caso de erro de rede ou API, retornamos o erro para a UI tratar
            return f"Erro: {str(e)}"
