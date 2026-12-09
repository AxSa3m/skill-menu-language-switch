# Skill Menu Language Switch · Bahasa Indonesia

[English](English.md) · [中文](../../README.md) · [हिन्दी](Hindi.md) · [Español](Spanish.md) · [العربية](Arabic.md) · [Français](French.md) · [বাংলা](Bengali.md) · [Português](Portuguese.md) · [Bahasa Indonesia](Indonesian.md) · [اردو](Urdu.md)

<a id="menu-comparisons"></a>

![Deskripsi 3D Chladni Render di menu Codex dalam bahasa Inggris di atas dan bahasa Mandarin dengan aksara sederhana di bawah](../images/skill-menu-before-after.png)

![Deskripsi plugin Template Creator di menu @ Codex dalam bahasa Inggris di atas dan bahasa Mandarin beraksara sederhana di bawah](../images/codex-plugin-template-creator-before-after.png)

![Deskripsi plugin peramban di menu @ Codex dalam bahasa Inggris di atas dan bahasa Mandarin beraksara sederhana di bawah](../images/codex-plugin-browser-before-after.png)

## Instalasi

Minta agen yang memiliki akses terminal untuk memasang alat ini dari repositori ini ke Codex dan menampilkan deskripsi dalam bahasa Indonesia. Untuk memasangnya sendiri, jalankan perintah berikut dengan Git dan Python 3.9 atau yang lebih baru.

```sh
git clone https://github.com/AxSa3m/skill-menu-language-switch.git
cd skill-menu-language-switch
python install.py --host codex --language "Bahasa Indonesia"
```

Untuk memasang alat sekarang dan memilih bahasa nanti, ganti perintah instalasi terakhir dengan `python install.py --host codex --defer`.

Jika hanya memakai terminal, isi setiap kolom `translation` di berkas permintaan, simpan salinannya sebagai `ready.json`, lalu jalankan perintah ini dari folder repositori dengan PyYAML terpasang.

```sh
python skill_language.py --host codex --language "Bahasa Indonesia" --import-translations ready.json
```

## Mengganti bahasa menu

Di Codex, ketik `$`, pilih `skill-menu-language`, lalu minta “Tampilkan dalam bahasa Indonesia”, “Ikuti bahasa sistem”, atau “Kembalikan deskripsi asli”. Untuk Grok Build, pasang dengan `--host grok` dan gunakan `/skill-menu-language`.

Hanya bahasa yang dipilih yang disiapkan. Saat pertama kali digunakan, agen menerjemahkan deskripsi lokal yang belum tersedia dan menyimpannya untuk penggunaan berikutnya. Jika terminal menampilkan `translations_required`, berkas yang ditunjuk oleh `request_file` masih perlu diterjemahkan dan diimpor. Membuka menu berikutnya tidak menjalankan layanan terjemahan atau proses latar belakang.

Sebagian deskripsi dari katalog jarak jauh dapat tetap memakai bahasa penerbit. Versi ini tidak mengubah deskripsi menu Claude Code.

Di menu `$` yang sama, deskripsi 3D Chladni Render tampil dalam bahasa Mandarin. Deskripsi Batch edit photos dari aplikasi masih dalam bahasa Inggris.

![Di menu $ yang sama, deskripsi 3D Chladni Render tampil dalam bahasa Mandarin. Deskripsi Batch edit photos dari aplikasi masih dalam bahasa Inggris.](../images/codex-local-and-app-skills.png)
