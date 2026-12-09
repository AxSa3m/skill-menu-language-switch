# Skill Menu Language Switch · English

[English](English.md) · [中文](../../README.md) · [हिन्दी](Hindi.md) · [Español](Spanish.md) · [العربية](Arabic.md) · [Français](French.md) · [বাংলা](Bengali.md) · [Português](Portuguese.md) · [Bahasa Indonesia](Indonesian.md) · [اردو](Urdu.md)

![The same 3D Chladni Render skill in the Codex menu, with its description in English above and Simplified Chinese below](../images/skill-menu-before-after.png)

[See three more comparisons](#menu-comparisons)

## Install

Ask an agent with terminal access to install this repository for Codex and switch the menu descriptions to English. To install by hand, run these commands with Git and Python 3.9 or later.

```sh
git clone https://github.com/AxSa3m/skill-menu-language-switch.git
cd skill-menu-language-switch
python install.py --host codex --language "English"
```

To install now and choose a language later, replace the installation command above with `python install.py --host codex --defer`.

For a terminal-only switch, fill in each `translation` in the request file, save a copy as `ready.json`, and apply it from the checkout with PyYAML installed.

```sh
python skill_language.py --host codex --language "English" --import-translations ready.json
```

## Use it in the native menu

Open `$` in Codex, choose `skill-menu-language`, then say “Switch to English”, “Use my system language”, or “Restore the original descriptions”. For Grok Build, install with `--host grok` and use `/skill-menu-language`.

Only the selected language is prepared. If a translation is missing, the agent translates the local descriptions on first use and caches them. From a plain terminal, a `translations_required` result means the file in `request_file` still needs translating and importing. Reopening the menu uses no translation service or background process.

Remote catalog descriptions (such as some Adobe skills) can stay in the publisher’s language. Claude Code’s menu has no display-only adapter in this release.

<a id="menu-comparisons"></a>

## More menu description comparisons

![Plugin descriptions in English and Simplified Chinese](../images/plugin-descriptions-en-zh.png)

![Word and PDF skill descriptions in English and Spanish](../images/skill-descriptions-en-es.png)

![Skill creation and installation in French and Arabic](../images/skill-descriptions-fr-ar.png)
