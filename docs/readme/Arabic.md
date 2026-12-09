# Skill Menu Language Switch · العربية

[English](English.md) · [中文](../../README.md) · [हिन्दी](Hindi.md) · [Español](Spanish.md) · [العربية](Arabic.md) · [Français](French.md) · [বাংলা](Bengali.md) · [Português](Portuguese.md) · [Bahasa Indonesia](Indonesian.md) · [اردو](Urdu.md)

<a id="menu-comparisons"></a>

![وصف مهارة 3D Chladni Render في قائمة Codex بالإنجليزية ثم بالصينية المبسطة](../images/skill-menu-before-after.png)

![وصف إضافة Template Creator في قائمة @ في Codex بالإنجليزية في الأعلى وبالصينية المبسطة في الأسفل](../images/codex-plugin-template-creator-before-after.png)

![وصف إضافة المتصفح في قائمة @ في Codex بالإنجليزية في الأعلى وبالصينية المبسطة في الأسفل](../images/codex-plugin-browser-before-after.png)

## التثبيت

اطلب من وكيل لديه صلاحية استخدام الطرفية تثبيت الأداة من هذا المستودع لـ Codex وعرض أوصاف القائمة بالعربية. للتثبيت اليدوي، نفّذ الأوامر التالية باستخدام Git وPython بإصدار 3.9 أو أحدث.

```sh
git clone https://github.com/AxSa3m/skill-menu-language-switch.git
cd skill-menu-language-switch
python install.py --host codex --language "العربية"
```

لتثبيت الأداة الآن واختيار اللغة لاحقًا، استبدل أمر التثبيت أعلاه بالأمر `python install.py --host codex --defer`.

إذا كنت تستخدم الطرفية وحدها، فاملأ حقل `translation` لكل عنصر في ملف الطلب، واحفظ نسخة باسم `ready.json`. ثم نفّذ الأمر التالي من مجلد المستودع باستخدام Python مع PyYAML.

```sh
python skill_language.py --host codex --language "العربية" --import-translations ready.json
```

## تغيير لغة الأوصاف

اكتب `$` في Codex واختر `skill-menu-language`، ثم اطلب «اعرض الأوصاف بالعربية» أو «استخدم لغة النظام» أو «استعد الأوصاف الأصلية». في Grok Build استخدم `--host grok` عند التثبيت ثم اختر `/skill-menu-language`.

تُجهَّز اللغة المختارة عند الحاجة. في المرة الأولى يترجم الوكيل الأوصاف المحلية التي لا تتوفر لها ترجمة ويحفظها للاستخدام اللاحق. إذا ظهر `translations_required` في الطرفية، فالملف المشار إليه في `request_file` يحتاج إلى الترجمة ثم الاستيراد. بعد ذلك لا يتطلب فتح القائمة خدمة ترجمة أو عملية تعمل في الخلفية.

قد تبقى أوصاف الكتالوجات البعيدة بلغة الناشر. لا يغيّر هذا الإصدار أوصاف قائمة Claude Code.

في قائمة `$` نفسها يظهر وصف 3D Chladni Render بالصينية، بينما يظل وصف Batch edit photos الذي يوفره التطبيق بالإنجليزية.

![في قائمة $ نفسها يظهر وصف 3D Chladni Render بالصينية، بينما يظل وصف Batch edit photos الذي يوفره التطبيق بالإنجليزية.](../images/codex-local-and-app-skills.png)
