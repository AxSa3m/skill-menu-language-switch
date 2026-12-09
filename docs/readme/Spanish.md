# Skill Menu Language Switch · Español

[English](English.md) · [中文](../../README.md) · [हिन्दी](Hindi.md) · [Español](Spanish.md) · [العربية](Arabic.md) · [Français](French.md) · [বাংলা](Bengali.md) · [Português](Portuguese.md) · [Bahasa Indonesia](Indonesian.md) · [اردو](Urdu.md)

<a id="menu-comparisons"></a>

![La misma habilidad 3D Chladni Render en el menú de Codex, con la descripción en inglés arriba y en chino simplificado abajo](../images/skill-menu-before-after.png)

![Menú @ de Codex con la descripción del complemento Template Creator en inglés arriba y en chino simplificado abajo](../images/codex-plugin-template-creator-before-after.png)

![Menú @ de Codex con la descripción del complemento de navegador en inglés arriba y en chino simplificado abajo](../images/codex-plugin-browser-before-after.png)

## Instalación

Pídele a un agente con acceso al terminal que instale este repositorio para Codex y muestre las descripciones en español. Para hacerlo a mano, ejecuta estos comandos con Git y Python 3.9 o posterior.

```sh
git clone https://github.com/AxSa3m/skill-menu-language-switch.git
cd skill-menu-language-switch
python install.py --host codex --language "Español"
```

Para instalar la herramienta ahora y elegir el idioma más tarde, sustituye el último comando por `python install.py --host codex --defer`.

Si usas solo el terminal, completa cada campo `translation` del archivo de solicitud, guarda una copia como `ready.json` y ejecuta este comando desde el repositorio con PyYAML instalado.

```sh
python skill_language.py --host codex --language "Español" --import-translations ready.json
```

## Cambiar de idioma

Escribe `$` en Codex, elige `skill-menu-language` y pide «Cambiar a español», «Usar el idioma del sistema» o «Restaurar las descripciones originales». En Grok Build, instala con `--host grok` y usa `/skill-menu-language`.

Solo se prepara el idioma elegido. La primera vez, el agente traduce los textos locales que faltan y guarda las traducciones. Si ejecutas el instalador desde el terminal y aparece `translations_required`, queda por traducir e importar el archivo indicado en `request_file`. Abrir el menú después no requiere un servicio de traducción ni un proceso en segundo plano.

Algunas descripciones de catálogos remotos conservan el idioma del editor. Esta versión no cambia el texto del menú de Claude Code.

En el mismo menú `$`, la descripción de 3D Chladni Render aparece en chino y la de Batch edit photos, que proviene de una app, sigue en inglés.

![En el mismo menú $, la descripción de 3D Chladni Render aparece en chino y la de Batch edit photos, que proviene de una app, sigue en inglés.](../images/codex-local-and-app-skills.png)
