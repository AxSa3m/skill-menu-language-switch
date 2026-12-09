# Skill Menu Language Switch · Português

[English](English.md) · [中文](../../README.md) · [हिन्दी](Hindi.md) · [Español](Spanish.md) · [العربية](Arabic.md) · [Français](French.md) · [বাংলা](Bengali.md) · [Português](Portuguese.md) · [Bahasa Indonesia](Indonesian.md) · [اردو](Urdu.md)

<a id="menu-comparisons"></a>

![A mesma habilidade 3D Chladni Render no menu do Codex, com a descrição em inglês e depois em chinês simplificado](../images/skill-menu-before-after.png)

![Menu @ do Codex com a descrição do plugin Template Creator em inglês acima e em chinês simplificado abaixo](../images/codex-plugin-template-creator-before-after.png)

![Menu @ do Codex com a descrição do plugin de navegador em inglês acima e em chinês simplificado abaixo](../images/codex-plugin-browser-before-after.png)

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

No mesmo menu `$`, a descrição de 3D Chladni Render aparece em chinês, enquanto a de Batch edit photos, fornecida por um aplicativo, continua em inglês.

![No mesmo menu $, a descrição de 3D Chladni Render aparece em chinês, enquanto a de Batch edit photos, fornecida por um aplicativo, continua em inglês.](../images/codex-local-and-app-skills.png)
