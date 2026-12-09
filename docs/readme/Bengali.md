# Skill Menu Language Switch · বাংলা

[English](English.md) · [中文](../../README.md) · [हिन्दी](Hindi.md) · [Español](Spanish.md) · [العربية](Arabic.md) · [Français](French.md) · [বাংলা](Bengali.md) · [Português](Portuguese.md) · [Bahasa Indonesia](Indonesian.md) · [اردو](Urdu.md)

<a id="menu-comparisons"></a>

![Codex মেনুতে 3D Chladni Render-এর বিবরণ প্রথমে ইংরেজিতে, পরে সরলীকৃত চীনা ভাষায়](../images/skill-menu-before-after.png)

![Codex-এর @ মেনুতে Template Creator প্লাগইনের বিবরণ উপরে ইংরেজিতে এবং নিচে সরলীকৃত চীনা ভাষায়](../images/codex-plugin-template-creator-before-after.png)

![Codex-এর @ মেনুতে ব্রাউজার প্লাগইনের বিবরণ উপরে ইংরেজিতে এবং নিচে সরলীকৃত চীনা ভাষায়](../images/codex-plugin-browser-before-after.png)

## ইনস্টলেশন

টার্মিনাল ব্যবহার করতে পারে এমন এজেন্টকে বলুন এই রিপোজিটরি থেকে Codex-এর জন্য টুলটি ইনস্টল করে মেনুর বিবরণ বাংলায় দেখাতে। নিজে ইনস্টল করতে Git এবং Python 3.9 বা পরবর্তী সংস্করণ দিয়ে এই কমান্ডগুলো চালান।

```sh
git clone https://github.com/AxSa3m/skill-menu-language-switch.git
cd skill-menu-language-switch
python install.py --host codex --language "বাংলা"
```

এখন ইনস্টল করে পরে ভাষা বেছে নিতে চাইলে উপরের ইনস্টলেশন কমান্ডটির বদলে `python install.py --host codex --defer` চালান।

শুধু টার্মিনাল ব্যবহার করলে অনুরোধের ফাইলে প্রতিটি `translation` পূরণ করুন। `ready.json` নামে একটি কপি সংরক্ষণ করে রিপোজিটরির ফোল্ডার থেকে PyYAML-সহ Python দিয়ে এই কমান্ড চালান।

```sh
python skill_language.py --host codex --language "বাংলা" --import-translations ready.json
```

## মেনুর ভাষা বদলানো

Codex-এ `$` লিখে `skill-menu-language` বেছে নিন। তারপর বলুন “বাংলায় দেখাও”, “সিস্টেমের ভাষা ব্যবহার করো” বা “মূল বিবরণ ফিরিয়ে আনো”। Grok Build-এর জন্য `--host grok` দিয়ে ইনস্টল করে `/skill-menu-language` ব্যবহার করুন।

শুধু নির্বাচিত ভাষার অনুবাদ প্রস্তুত হয়। প্রথমবার এজেন্ট স্থানীয় বিবরণগুলোর অনুপস্থিত অনুবাদ তৈরি করে সংরক্ষণ করে। টার্মিনালে `translations_required` দেখালে `request_file`-এ উল্লেখ করা ফাইলটি অনুবাদ করে আমদানি করতে হবে। পরে মেনু খুলতে কোনো অনুবাদ পরিষেবা বা ব্যাকগ্রাউন্ড প্রক্রিয়া লাগে না।

দূরবর্তী ক্যাটালগের কিছু বিবরণ প্রকাশকের ভাষাতেই দেখা যেতে পারে। এই সংস্করণ Claude Code-এর মেনুর বিবরণ বদলায় না।

একই `$` মেনুতে 3D Chladni Render-এর বিবরণ চীনা ভাষায় দেখা যাচ্ছে। অ্যাপ থেকে আসা Batch edit photos-এর বিবরণ এখনও ইংরেজিতে।

![একই $ মেনুতে 3D Chladni Render-এর বিবরণ চীনা ভাষায় দেখা যাচ্ছে। অ্যাপ থেকে আসা Batch edit photos-এর বিবরণ এখনও ইংরেজিতে।](../images/codex-local-and-app-skills.png)
