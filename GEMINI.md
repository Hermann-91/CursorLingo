# Projeto: Tradutor Select Cursor (Linux / Zorin OS - Wayland)

## 1. Objetivo do Projeto
Desenvolver um aplicativo desktop em Python focado em ambiente **Wayland**. Para contornar as restrições de segurança do Wayland, o aplicativo opera em modo **Standalone**:
* **Gatilho:** O script é executado por um atalho customizado configurado diretamente no Sistema Operacional (ex: `Ctrl + Shift + Espaço`).
* **Funcionamento:** Ao ser acionado, o script captura o texto selecionado via Seleção Primária, traduz e exibe um popup estilizado na posição atual do mouse.
* **Ciclo de Vida:** O script exibe a tradução e encerra seu processo assim que a janela é fechada (Esc ou perda de foco).

## 2. Stack Tecnológica
* **Linguagem:** Python 3.10+
* **OS Alvo:** Linux (Zorin OS / Ubuntu base - **Wayland**).
* **Tradução:** Biblioteca `deep-translator`.
* **Área de Transferência:** Uso de `wl-clipboard` (`wl-paste -p`) para capturar o **Primary Selection**.
* **Interface Gráfica (UI):** `PyQt6` (Frameless, Always-on-top).

## 3. Arquitetura e Padrões (Boas Práticas e SOLID)
O projeto segue uma separação clara de responsabilidades:
* **Core (Domínio):** Interfaces para serviços de tradução e clipboard.
* **Services:** Classes concretas para `wl-clipboard` e `deep-translator`.
* **UI:** Camada visual (PyQt6) desacoplada da lógica de tradução.
* **Orquestrador (main.py):** Ponto de entrada que coordena o fluxo de dados e encerra o app ao final.

## 4. Fluxo de Execução Exigido
1. O usuário seleciona um texto e pressiona o atalho do sistema (que roda `python3 src/main.py`).
2. O script verifica a presença do `wl-paste`.
3. Captura o texto da Seleção Primária.
4. Abre o popup PyQt6 imediatamente exibindo "Carregando...".
5. Realiza a tradução de forma assíncrona (QThread) para não travar a UI.
6. Atualiza o popup com o texto traduzido e formatação legível.
7. O popup fecha ao pressionar `Esc` ou clicar fora, encerrando o script.

## 5. Instruções para o Assistente (Você)
* Escreva código limpo, com *Type Hints* e *Docstrings*.
* Trate exceções com elegância (ex: erro de conexão ou clipboard vazio).
* Como o ambiente é Wayland, foque na simplicidade do script standalone acionado por atalho externo.
* Quando eu pedir para codificar uma parte do sistema, foque *apenas* naquela camada solicitada.
