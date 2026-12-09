# Skill Menu Language Switch · Français

[English](English.md) · [中文](../../README.md) · [हिन्दी](Hindi.md) · [Español](Spanish.md) · [العربية](Arabic.md) · [Français](French.md) · [বাংলা](Bengali.md) · [Português](Portuguese.md) · [Bahasa Indonesia](Indonesian.md) · [اردو](Urdu.md)

![La même compétence 3D Chladni Render dans Codex, avec sa description en anglais puis en chinois simplifié](../images/skill-menu-before-after.png)

[Voir trois autres comparaisons](#menu-comparisons)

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

<a id="menu-comparisons"></a>

## Autres exemples de descriptions

![Descriptions des plugins en anglais et en chinois simplifié](../images/plugin-descriptions-en-zh.png)

![Descriptions des compétences Word et PDF en anglais et en espagnol](../images/skill-descriptions-en-es.png)

![Création et installation de compétences en français et en arabe](../images/skill-descriptions-fr-ar.png)
