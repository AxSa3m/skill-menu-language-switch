# Skill Menu Language Switch · Français

[English](English.md) · [中文](../../README.md) · [हिन्दी](Hindi.md) · [Español](Spanish.md) · [العربية](Arabic.md) · [Français](French.md) · [বাংলা](Bengali.md) · [Português](Portuguese.md) · [Bahasa Indonesia](Indonesian.md) · [اردو](Urdu.md)

<a id="menu-comparisons"></a>

![La même compétence 3D Chladni Render dans Codex, avec sa description en anglais puis en chinois simplifié](../images/skill-menu-before-after.png)

![Menu @ de Codex, description du plugin Template Creator en anglais en haut et en chinois simplifié en bas](../images/codex-plugin-template-creator-before-after.png)

![Menu @ de Codex, description du plugin navigateur en anglais en haut et en chinois simplifié en bas](../images/codex-plugin-browser-before-after.png)

## Installation

Demandez à un agent ayant accès au terminal d’installer ce dépôt pour Codex et d’afficher les descriptions en français. Pour une installation manuelle, utilisez Git et Python 3.9 ou ultérieur.

```sh
git clone https://github.com/AxSa3m/skill-menu-language-switch.git
cd skill-menu-language-switch
python install.py --host codex --language "Français"
```

Pour installer l’outil et choisir la langue plus tard, remplacez la dernière commande d’installation par `python install.py --host codex --defer`.

Si vous utilisez uniquement le terminal, remplissez chaque champ `translation` du fichier de demande. Enregistrez une copie sous `ready.json`, puis lancez cette commande depuis le dépôt avec PyYAML installé.

```sh
python skill_language.py --host codex --language "Français" --import-translations ready.json
```

## Changer de langue

Dans Codex, tapez `$`, choisissez `skill-menu-language`, puis demandez « Passer au français », « Suivre la langue du système » ou « Rétablir les descriptions d’origine ». Pour Grok Build, installez avec `--host grok` et utilisez `/skill-menu-language`.

Seule la langue choisie est préparée. À la première utilisation, l’agent traduit les descriptions locales manquantes et conserve les traductions. Si le terminal affiche `translations_required`, il reste à traduire et à importer le fichier indiqué par `request_file`. Ouvrir le menu ne lance ensuite aucun service de traduction ni processus en arrière-plan.

Les descriptions issues d’un catalogue distant peuvent rester dans la langue de l’éditeur. Cette version ne modifie pas les descriptions du menu de Claude Code.

Dans le même menu `$`, la description de 3D Chladni Render apparaît en chinois. Celle de Batch edit photos, fournie par une application, reste en anglais.

![Dans le même menu $, la description de 3D Chladni Render apparaît en chinois. Celle de Batch edit photos, fournie par une application, reste en anglais.](../images/codex-local-and-app-skills.png)
