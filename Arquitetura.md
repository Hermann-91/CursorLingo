# Arquitetura do Projeto (Wayland Standalone)

## 1. Estrutura de Pastas
```text
tradutor-select-cursor/
├── src/
│   ├── main.py                 # Orquestrador (acionado por atalho do SO)
│   ├── core/
│   │   ├── interfaces.py       # Contratos (ITranslator, IClipboard)
│   │   └── config.py           # Gerenciamento de idiomas
│   ├── services/
│   │   ├── translator.py       # Implementação da deep-translator
│   │   └── clipboard.py        # Wrapper para wl-clipboard (Wayland Primary)
│   └── ui/
│       └── popup.py            # Janela PyQt6 (estilização e comportamento)
├── requirements.txt
└── GEMINI.md
```

## 2. Componentes e Responsabilidades

### Core (Domínio)
- **Interfaces:** Define `ITranslator` e `IClipboard`.
- **Config:** Gerencia as preferências de tradução (ex: de 'auto' para 'pt').

### Services (Infraestrutura)
- **ClipboardService:**
    - Executa `wl-paste -p` para obter a seleção primária.
    - Trata erros caso o comando não exista ou a seleção esteja vazia.
- **TranslatorService:**
    - Chama a API via `deep-translator`.
    - Retorna a tradução ou mensagem de erro amigável.

### UI (Apresentação)
- **TranslationPopup (PyQt6):**
    - Janela sem bordas, sempre no topo.
    - Exibe "Carregando..." enquanto a tradução ocorre em uma thread separada.
    - Posiciona-se nas coordenadas atuais do mouse (via QCursor).
    - Fecha-se ao perder o foco ou pressionar `Esc`.

## 3. Fluxo de Dados
1. O atalho do SO executa `python src/main.py`.
2. `main.py` obtém o texto via `ClipboardService`.
3. Se houver texto, `main.py` inicializa o `TranslationPopup`.
4. O `TranslationPopup` dispara a tradução via `TranslatorService` em uma thread secundária.
5. A UI é atualizada com o resultado.
6. O fechamento da janela encerra o script.
