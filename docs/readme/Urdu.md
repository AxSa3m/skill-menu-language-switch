# Skill Menu Language Switch · اردو

[English](English.md) · [中文](../../README.md) · [हिन्दी](Hindi.md) · [Español](Spanish.md) · [العربية](Arabic.md) · [Français](French.md) · [বাংলা](Bengali.md) · [Português](Portuguese.md) · [Bahasa Indonesia](Indonesian.md) · [اردو](Urdu.md)

<a id="menu-comparisons"></a>

![Codex مینو میں 3D Chladni Render کی تفصیل اوپر انگریزی میں اور نیچے آسان چینی رسم الخط میں](../images/skill-menu-before-after.png)

![Codex کے @ مینو میں Template Creator پلگ ان کی تفصیل اوپر انگریزی میں اور نیچے آسان چینی رسم الخط میں](../images/codex-plugin-template-creator-before-after.png)

![Codex کے @ مینو میں براؤزر پلگ ان کی تفصیل اوپر انگریزی میں اور نیچے آسان چینی رسم الخط میں](../images/codex-plugin-browser-before-after.png)

## تنصیب

کسی ایسے ایجنٹ سے جسے ٹرمینل تک رسائی ہو، کہیں کہ اس ریپوزٹری سے Codex کے لیے ٹول نصب کرے اور مینو کی تفصیل اردو میں دکھائے۔ خود نصب کرنے کے لیے Git اور Python 3.9 یا اس سے جدید ورژن کے ساتھ یہ کمانڈز چلائیں۔

```sh
git clone https://github.com/AxSa3m/skill-menu-language-switch.git
cd skill-menu-language-switch
python install.py --host codex --language "اردو"
```

اگر ابھی ٹول نصب کرنا چاہتے ہیں اور زبان بعد میں چننا چاہتے ہیں تو اوپر دی گئی تنصیب کی آخری کمانڈ کی جگہ `python install.py --host codex --defer` چلائیں۔

اگر آپ صرف ٹرمینل استعمال کر رہے ہیں تو درخواست کی فائل میں ہر `translation` بھریں، ایک نقل `ready.json` کے نام سے محفوظ کریں، اور ریپوزٹری کے فولڈر سے PyYAML کے ساتھ یہ کمانڈ چلائیں۔

```sh
python skill_language.py --host codex --language "اردو" --import-translations ready.json
```

## مینو کی زبان بدلیں

Codex میں `$` لکھیں اور `skill-menu-language` منتخب کریں۔ پھر کہیں «اردو میں دکھائیں»، «سسٹم کی زبان استعمال کریں» یا «اصل تفصیل بحال کریں»۔ Grok Build کے لیے تنصیب کے وقت `--host grok` دیں اور `/skill-menu-language` استعمال کریں۔

صرف منتخب زبان کی تیاری ہوتی ہے۔ پہلی بار ایجنٹ ان مقامی تفصیلات کا ترجمہ کرتا ہے جن کا ترجمہ دستیاب نہیں، اور انہیں محفوظ کر لیتا ہے۔ اگر ٹرمینل میں `translations_required` آئے تو `request_file` میں بتائی گئی فائل کا ترجمہ کر کے اسے درآمد کرنا ہوگا۔ اس کے بعد مینو کھولنے کے لیے کسی ترجمے کی سروس یا پس منظر میں چلنے والے پروگرام کی ضرورت نہیں ہوتی۔

آن لائن کیٹلاگ سے آنے والی کچھ تفصیلات ناشر کی زبان میں رہ سکتی ہیں۔ یہ ورژن Claude Code کے مینو کی تفصیلات تبدیل نہیں کرتا۔

اسی `$` مینو میں 3D Chladni Render کی تفصیل چینی میں ہے جبکہ ایپ سے آنے والے Batch edit photos کی تفصیل اب بھی انگریزی میں ہے۔

![اسی $ مینو میں 3D Chladni Render کی تفصیل چینی میں ہے جبکہ ایپ سے آنے والے Batch edit photos کی تفصیل اب بھی انگریزی میں ہے۔](../images/codex-local-and-app-skills.png)
