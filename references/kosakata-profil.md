# Kosakata profil — audio-analyzer

Kosakata tetap supaya label profil antar-laporan konsisten dan bisa dibandingkan. Semua kosakata ini adalah bahasa **tafsir berlabel `[INFERENSI]`** — ia dipakai sesudah angka, tidak pernah menggantikan angka.

## 1. Profil suara (lapis 2) — dari lima sumbu `casting-suara`

Profil penutur ditulis dalam lima unsur yang sama dengan model casting, supaya resep rekreasi (lapis 6) bisa diserahkan ke `casting-suara` tanpa terjemahan ulang:

- **Nada dasar**: rendah · menengah-rendah · menengah · menengah-tinggi · tinggi (ditopang pitch median bila terukur; tanpa pitch, ditulis dari sumber (a)–(c) prinsip 7 SKILL.md dan dilabeli kesan/`[INFERENSI]`; tanpa ketiganya `[TIDAK TERUKUR]`).
- **Energi**: tenang · stabil · bersemangat · meledak (ditopang energi per segmen + rentang dinamika).
- **Tempo**: lambat · sedang · cepat · berubah-ubah (ditopang WPM per segmen — angka dulu, kata sifat kemudian).
- **Tekstur**: halus · hangat · serak/kasar · breathy/lirih · datar berita.
- **Register penyampaian**: formal · semi-santai · santai (EN: formal · conversational · casual) — dinilai dari diksi transkrip + penyampaian, bukan dari topik.

Karakter ringkas satu baris dirakit dari unsur di atas, mis. "dewasa, hangat, nada menengah-rendah, tempo sedang stabil, tegas lembut" — format yang sama dengan profil tertulis `casting-suara`.

## 2. Emosi per segmen (lapis 2) — kerangka emosi campuran (dominan + bocor)

Kerangka ini berasal dari script-forge (§6.5): satu baris/segmen boleh membawa dua emosi sekaligus — yang dominan di permukaan dan yang bocor lewat penyampaian.

Format: `dominan: <emosi> · bocor: <emosi> (lewat <getar/napas/tempo/volume>)`.

- Dominan = emosi permukaan segmen (yang menentukan kesan utama); bocor = emosi kedua yang terasa lewat penyampaian.
- Satu emosi tunggal sah bila momennya tunggal; campuran tanpa penanda dominan/bocor = belum lengkap.
- Penopang terukur yang wajib disebut: perubahan tempo (WPM segmen vs keseluruhan), perubahan energi/volume, perubahan pitch (bila terukur). Emosi tanpa penopang yang bisa ditunjuk tidak ditulis.
- Kosakata emosi mengikuti kebutuhan segmen (tegang, pasrah-sedih, lega, marah tertahan, gembira, takut, dst.) — bukan daftar tertutup; yang tertutup hanyalah format dominan+bocor-nya.

## 3. Karakter musik (lapis 3)

Dua tingkat, jangan dicampur:

- **Terukur alat / dari sumber (a)–(c) prinsip 7**: rentang segmen, energi relatif, ada/tidak vokal, keluarga bunyi yang jelas (senar tiup penuh / piano tunggal / elektronik / perkusi dominan), tempo perkiraan (angka hanya bila dihitung dari ketukan; selain itu kata: lambat/sedang/cepat berlabel `[INFERENSI]`).
- **Mood/genre `[INFERENSI]`**: tegang, melankolis, hangat, heroik, misterius, ringan, dst. + genre kasar bila bunyinya jelas (orkestral sinematik, ambient, lo-fi, tradisional). Satu segmen satu label mood utama; label kedua ditulis sebagai catatan, bukan ditumpuk.

## 4. Jenis kejadian SFX (lapis 4) — taksonomi tetap

| Jenis | Isi | Fungsi lazim terhadap beat |
|---|---|---|
| Transisi / whoosh | desis geser, swoosh, riser pendek antar adegan | menandai pindah adegan/bab, menghaluskan potongan |
| Dampak / impact | dentum, sub-bass drop, pukulan sesaat | memukul klimaks, twist, pengungkapan |
| Penekanan angka/momen | ding, pop, ketik/typewriter, bunyi kas | menekankan angka, kartu, kata kunci |
| Ambience / ruang | hujan, angin, keramaian, mesin, ruang hening | membangun tempat, berjalan di bawah adegan (berentang) |
| Bunyi dunia / diegetik | pintu, langkah, kendaraan, petir — bunyi dari peristiwa di cerita | menambatkan adegan ke dunianya |
| Hening disengaja | semua lapis atau VO berhenti pada posisi bermakna | pukulan emosi, ruang sebelum pengungkapan |

Kejadian di luar enam jenis ini ditulis deskriptif dengan jenis terdekat + catatan, bukan dipaksakan masuk.

### Sumbu kedua: fungsi cue (jenis × fungsi)

Enam jenis di atas menjawab *bunyi apa*; setiap kejadian juga wajib dicatat **fungsinya** — tugas bunyi itu terhadap beat. Taksonomi fungsi empat kelompok: *(diserap dari sub-skill suggest-sfx, hassancs91/claude-youtube-editor, MIT, 2026-12-02; digabung ke taksonomi jenis di atas, bukan menggantikannya.)*

| Fungsi | Tugas terhadap beat | Jenis yang lazim memikulnya |
|---|---|---|
| Gerak (motion) | Mengantar mata/telinga melewati potongan atau gerakan di layar | Transisi / whoosh |
| Tegangan (tension) | Membangun antisipasi sebelum pengungkapan atau pukulan | Riser (di bawah Transisi), ambience yang menaik |
| Tekanan (emphasis) | Menandai momen, angka, atau kata kunci supaya tertanam | Dampak / impact, Penekanan angka/momen |
| Sentak (snap) | Mengunci mikro-aksi singkat di layar (klik, ketuk, cap, flip) | Penekanan dalam bentuk paling ringan dan singkat — bedakan dari Tekanan lewat durasi dan bobotnya |

Aturan pakai:

- Satu kejadian = satu jenis + satu fungsi utama. Bila fungsi kedua terasa nyata, tulis sebagai catatan, jangan ditumpuk sebagai label ganda.
- **Lapisan pada momen puncak**: momen terbesar lazimnya memikul dua fungsi berurutan (Tegangan → Tekanan, atau Gerak → Sentak) sebagai dua kejadian terpisah pada timestamp sama/bersebelahan; inventaris mencatat keduanya dan menandainya sebagai satu lapisan, karena di situlah pola desain bunyi referensi paling terbaca.
- Fungsi adalah `[INFERENSI]` yang ditopang posisi kejadian terhadap beat; jenis adalah deskripsi bunyi. Keduanya dilaporkan terpisah supaya pembaca tahu mana bunyi, mana tafsir tugasnya.

### Metadata klip untuk resep rekreasi (lapis 6)

Bila sebuah kejadian referensi akan direkreasi dari pustaka bunyi, klip kandidatnya dikenal dari **metadata terukurnya**, bukan dari nama berkas: catat `peak` (dBFS) dan `loudness` (LUFS) tiap klip. Klip-klip pustaka dinormalisasi ke kisaran −20 LUFS supaya gain per cue pada resep bermakna perseptual dan bisa dibandingkan antar klip. Catatan ukur: klip transient singkat (sentak/pukulan perkusif) menabrak langit-langit peak sebelum mencapai target loudness, sehingga terbaca beberapa dB lebih pelan daripada klip berkelanjutan pada normalisasi yang sama — resep rekreasi menandai klip semacam itu supaya gain-nya tidak ditiru mentah-mentah.
