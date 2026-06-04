<div align="center">

# 🌐 CursorLingo
*(Antigo Tradutor Select Cursor)*

**A tradução na ponta do seu mouse, nativa para Linux Wayland.**

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://python.org)
[![PyQt6](https://img.shields.io/badge/UI-PyQt6-green.svg)](https://pypi.org/project/PyQt6/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Platform: Linux](https://img.shields.io/badge/Platform-Linux%20Wayland-lightgrey.svg)]()

</div>

<br/>

O **CursorLingo** é um utilitário leve e open-source para Linux (otimizado para ambientes Wayland como Zorin OS e Ubuntu). Ele permite traduzir qualquer texto na tela do seu computador instantaneamente: basta selecionar o texto e pressionar um atalho de teclado. Um popup flutuante e minimalista aparecerá com a tradução, exatamente nas coordenadas do seu cursor.

---

## ✨ Features (Por que usar?)

* 🚀 **Instantâneo (Zero Cliques):** Esqueça o `Ctrl+C`. O CursorLingo lê o *Primary Selection* nativo do Linux. Basta grifar o texto com o mouse.
* 🛡️ **Wayland Native:** Projetado para funcionar dentro das rígidas regras de segurança do Wayland, contornando a necessidade de captura global de tela.
* 🪶 **Leve e Standalone:** O script só roda quando você aperta o atalho e se encerra sozinho assim que você fecha o popup. Zero consumo de RAM em background!
* 🎨 **UI Elegante:** Interface frameless, transparente e moderna feita em PyQt6 que desaparece ao perder o foco.
* 🌎 **Tradução Global:** Usa o poderoso `deep-translator` para traduzir mais de 100 idiomas (com detecção automática da língua de origem).

---

## 🛠️ Pré-requisitos

Por ser otimizado para o protocolo **Wayland**, o aplicativo depende do utilitário `wl-clipboard` para capturar a seleção primária.

**No Ubuntu / Zorin OS / Debian:**
```bash
sudo apt update && sudo apt install wl-clipboard -y
```

---

## 📦 Instalação

1. **Clone o repositório:**
```bash
git clone https://github.com/SEU_USUARIO/cursor-lingo.git
cd cursor-lingo
```

2. **Crie um ambiente virtual Python (Recomendado):**
Isso evita conflitos com os pacotes do seu sistema operacional.
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Instale as dependências Python:**
```bash
pip install -r requirements.txt
```

---

## ⌨️ Configurando o Atalho (Gnome / Zorin OS)

Para que a mágica aconteça, você precisa vincular o script a um atalho global no seu sistema operacional.

1. Abra as **Configurações** do sistema.
2. Vá em **Teclado** -> **Visualizar e Personalizar Atalhos** -> **Atalhos Personalizados**.
3. Adicione um novo atalho (+):
   - **Nome:** `CursorLingo Translate`
   - **Comando:** `/caminho/absoluto/para/cursor-lingo/venv/bin/python /caminho/absoluto/para/cursor-lingo/src/main.py`
     *(Exemplo: `/home/user/Projetos/cursor-lingo/venv/bin/python /home/user/Projetos/cursor-lingo/src/main.py`)*
   - **Atalho:** Pressione as teclas desejadas (Recomendação: `Ctrl + Shift + Espaço`).

---

## 🚀 Como Usar

1. **Selecione um texto:** Em um navegador, terminal, PDF ou editor de código. (Apenas selecione, não precisa copiar).
2. **Pressione o atalho:** Aperte o atalho configurado.
3. **Leia:** O popup aparecerá flutuando perto do mouse.
4. **Feche:** Clique em qualquer outro lugar da tela (ou aperte `Esc`) e o popup desaparecerá.

---

## ⚙️ Personalização

Você pode ajustar o idioma alvo, fontes e cores editando o arquivo `src/core/config.py`:
```python
class AppConfig:
    source_lang: str = "auto"   # Detecta automaticamente o idioma de origem
    target_lang: str = "pt"     # Idioma de saída (Português)
    font_size: int = 12         # Tamanho da fonte do popup
```

---

## 🤝 Como Contribuir (Open Source)

O **CursorLingo** é feito pela comunidade e para a comunidade! Sinta-se à vontade para ajudar:

1. Faça um **Fork** do projeto.
2. Crie sua Feature Branch (`git checkout -b feature/IncrivelFeature`).
3. Faça o Commit de suas mudanças (`git commit -m 'Add alguma IncrívelFeature'`).
4. Faça o Push para a Branch (`git push origin feature/IncrivelFeature`).
5. Abra um **Pull Request**.

Ideias de contribuição:
* Adicionar suporte oficial para X11 (via `xclip`).
* Cache local de palavras já traduzidas.
* Opção de tocar áudio com a pronúncia.

---

## 📝 Licença

Distribuído sob a licença MIT. Veja `LICENSE` para mais informações.
