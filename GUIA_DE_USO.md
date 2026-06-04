# 📖 Guia de Uso - Tradutor Select Cursor

Este aplicativo permite traduzir textos instantaneamente ao selecioná-los e pressionar um atalho global. Ele foi otimizado para **Linux (Zorin OS / Ubuntu)** usando o protocolo **Wayland**.

---

## 🛠️ 1. Requisitos do Sistema

Antes de tudo, você precisa garantir que a ferramenta de área de transferência do Wayland esteja instalada:

```bash
sudo apt update && sudo apt install wl-clipboard -y
```

---

## 📦 2. Instalação e Configuração

Siga estes passos dentro da pasta do projeto (`tradutor-select-cursor`):

### Passo A: Criar o Ambiente Virtual Python
Isso isola o aplicativo para que ele não interfira no resto do seu sistema.
```bash
python3 -m venv venv
```

### Passo B: Instalar Dependências Python
```bash
source venv/bin/activate
pip install -r requirements.txt
```

---

## ⌨️ 3. Configurando o Atalho Global (Zorin OS)

Para usar o tradutor em qualquer lugar (Navegador, PDF, etc), você deve configurar um atalho no seu sistema:

1. Abra as **Configurações** do sistema.
2. Vá em **Teclado** -> **Visualizar e Personalizar Atalhos**.
3. Selecione **Atalhos Personalizados** e clique no botão **+**.
4. Preencha os campos:
   - **Nome:** `Tradutor Select Cursor`
   - **Comando:** `/home/hermann/Documentos/Pasta_Code/Projetos/tradutor-select-cursor/venv/bin/python /home/hermann/Documentos/Pasta_Code/Projetos/tradutor-select-cursor/src/main.py`
   - **Atalho:** Escolha sua combinação favorita (Ex: `Ctrl + Shift + Espaço`).

---

## 🚀 4. Como Usar

1. **Selecione o Texto:** Use o mouse para selecionar qualquer texto em inglês (ou outro idioma). 
   *Nota: Não precisa apertar Ctrl+C, apenas selecione.*
2. **Pressione o Atalho:** Use a combinação de teclas que você configurou (ex: `Ctrl + Shift + Espaço`).
3. **Veja a Tradução:** Um popup aparecerá instantaneamente próximo ao seu mouse.
4. **Fechar:**
   - A janela fecha automaticamente se você **clicar fora** dela.
   - Você também pode pressionar a tecla **Esc**.

---

## ⚙️ 5. Personalização (Opcional)

Se quiser mudar o idioma de destino ou o tamanho da fonte, você pode editar o arquivo `src/core/config.py`:
- `target_lang`: Idioma para o qual o texto será traduzido (padrão: `pt`).
- `font_size`: Tamanho da letra no popup.
