# Skill Menu Language Switch · हिन्दी

[English](English.md) · [中文](../../README.md) · [हिन्दी](Hindi.md) · [Español](Spanish.md) · [العربية](Arabic.md) · [Français](French.md) · [বাংলা](Bengali.md) · [Português](Portuguese.md) · [Bahasa Indonesia](Indonesian.md) · [اردو](Urdu.md)

<a id="menu-comparisons"></a>

![Codex मेनू में 3D Chladni Render का विवरण ऊपर अंग्रेज़ी में और नीचे सरलीकृत चीनी में](../images/skill-menu-before-after.png)

![Codex के @ मेनू में Template Creator प्लगइन का विवरण ऊपर अंग्रेज़ी में और नीचे सरलीकृत चीनी में](../images/codex-plugin-template-creator-before-after.png)

![Codex के @ मेनू में ब्राउज़र प्लगइन का विवरण ऊपर अंग्रेज़ी में और नीचे सरलीकृत चीनी में](../images/codex-plugin-browser-before-after.png)

## स्थापना

टर्मिनल चला सकने वाले एजेंट से कहें कि वह इस रिपॉज़िटरी से Codex के लिए टूल इंस्टॉल करे और मेनू के विवरण हिन्दी में दिखाए। खुद इंस्टॉल करने के लिए Git और Python 3.9 या उसके बाद के संस्करण के साथ ये कमांड चलाएँ।

```sh
git clone https://github.com/AxSa3m/skill-menu-language-switch.git
cd skill-menu-language-switch
python install.py --host codex --language "हिन्दी"
```

यदि भाषा बाद में चुनना चाहें तो ऊपर दी गई इंस्टॉलेशन कमांड की जगह `python install.py --host codex --defer` चलाएँ।

यदि आप केवल टर्मिनल इस्तेमाल कर रहे हैं, तो अनुरोध फ़ाइल में हर `translation` भरें। उसे `ready.json` नाम से सहेजें और PyYAML वाले Python से रिपॉज़िटरी में यह कमांड चलाएँ।

```sh
python skill_language.py --host codex --language "हिन्दी" --import-translations ready.json
```

## मेनू की भाषा बदलें

Codex में `$` लिखें और `skill-menu-language` चुनें। फिर कहें “हिन्दी में दिखाओ”, “सिस्टम की भाषा इस्तेमाल करो” या “मूल विवरण वापस लाओ”। Grok Build में `--host grok` से इंस्टॉल करें और `/skill-menu-language` चुनें।

केवल चुनी हुई भाषा तैयार होती है। पहली बार एजेंट स्थानीय विवरणों के छूटे हुए अनुवाद बनाकर सहेजता है। टर्मिनल में `translations_required` आए तो `request_file` में दी गई फ़ाइल का अनुवाद करके उसे आयात करना बाकी है। बाद में मेनू खोलने पर अनुवाद सेवा या पृष्ठभूमि प्रक्रिया की ज़रूरत नहीं होती।

दूरस्थ सूची से आने वाले कुछ विवरण प्रकाशक की भाषा में रह सकते हैं। इस संस्करण में Claude Code के मेनू के लिए अलग प्रदर्शन फ़ील्ड का समर्थन नहीं है।

इसी `$` मेनू में 3D Chladni Render का विवरण चीनी में है। ऐप से आए Batch edit photos का विवरण अब भी अंग्रेज़ी में है।

![इसी $ मेनू में 3D Chladni Render का विवरण चीनी में है। ऐप से आए Batch edit photos का विवरण अब भी अंग्रेज़ी में है।](../images/codex-local-and-app-skills.png)
