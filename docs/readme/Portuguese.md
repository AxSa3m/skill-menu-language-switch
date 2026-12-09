# Skill Menu Language Switch · Português

[English](English.md) · [中文](../../README.md) · [हिन्दी](Hindi.md) · [Español](Spanish.md) · [العربية](Arabic.md) · [Français](French.md) · [বাংলা](Bengali.md) · [Português](Portuguese.md) · [Bahasa Indonesia](Indonesian.md) · [اردو](Urdu.md)

![A mesma habilidade 3D Chladni Render no menu do Codex, com a descrição em inglês e depois em chinês simplificado](../images/skill-menu-before-after.png)

[Ver mais três comparações](#menu-comparisons)

## Instalação

Peça a um agente com acesso ao terminal que instale este repositório para o Codex e apresente as descrições em português. Para instalar manualmente, execute os comandos abaixo com Git e Python 3.9 ou superior.

```sh
git clone https://github.com/AxSa3m/skill-menu-language-switch.git
cd skill-menu-language-switch
python install.py --host codex --language "Português"
```

Para instalar agora e escolher o idioma mais tarde, substitua o último comando de instalação por `python install.py --host codex --defer`.

Se estiver a usar apenas o terminal, preencha cada campo `translation` do pedido, guarde uma cópia como `ready.json` e execute o comando na pasta do repositório com o PyYAML instalado.

```sh
python skill_language.py --host codex --language "Português" --import-translations ready.json
```

## Como mudar o idioma

No Codex, digite `$`, selecione `skill-menu-language` e peça «Mudar para português», «Usar o idioma do sistema» ou «Restaurar as descrições originais». Também pode pedir português do Brasil ou de Portugal. No Grok Build, instale com `--host grok` e use `/skill-menu-language`.

Apenas o idioma escolhido é preparado. Na primeira utilização, o agente traduz as descrições locais em falta e guarda as traduções. Se o terminal apresentar `translations_required`, é preciso traduzir e importar o ficheiro indicado em `request_file`. Abrir o menu depois disso dispensa serviços de tradução e processos em segundo plano.

Algumas descrições de catálogos remotos podem continuar no idioma do fornecedor. Esta versão não altera as descrições do menu do Claude Code.

<a id="menu-comparisons"></a>

## Outros exemplos de descrições

![Descrições de plugins em inglês e chinês simplificado](../images/plugin-descriptions-en-zh.png)

![Habilidades de Word e PDF em inglês e espanhol](../images/skill-descriptions-en-es.png)

![Criação e instalação de habilidades em francês e árabe](../images/skill-descriptions-fr-ar.png)
