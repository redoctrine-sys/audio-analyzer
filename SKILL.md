---
name: audio-analyzer
description: "Membedah audio video/audio referensi menjadi SATU laporan bedah audio berlapis: voice-over, musik latar (BGM), dan efek suara (SFX), dengan angka terukur (LUFS, tempo bicara, peta hening) dan resep rekreasi per lapis. Pendalaman lapis (4) voice/audio video-analyzer; pasangan script-analyzer (itu teksnya, ini bunyinya). Angka dan timestamp hanya dari keluaran alat; identifikasi musik/SFX tidak pernah ditulis sebagai fakta tanpa bukti. Gunakan saat diminta membedah, menganalisis, atau meneliti suara/VO/musik/SFX video referensi untuk ditiru, dipelajari, atau direkreasi. BUKAN untuk memproduksi suara/VO/musik (casting-suara, pencipta-bgm-sfx) dan BUKAN QC produksi sendiri."
---

# Audio Analyzer

Skill ini **membedah bunyi**: ia mengambil video/audio referensi dan menghasilkan satu laporan bedah audio tiga lapis — **VO, BGM, SFX** — dengan angka dasar terukur bersama dan resep rekreasi per lapis. Ia adalah pasangan `script-analyzer` (yang membedah teks video yang sama) dan pendalaman lapis (4) `video-analyzer`: bila `video-analyzer` memberi ringkasan audio beberapa baris di dalam bedah video penuh, skill ini membedah audionya saja sampai ke per segmen dan per kejadian bunyi.

Skill ini **tidak** memproduksi suara (casting/generate VO adalah `casting-suara` dan rantai produksi), **tidak** memilih musik/SFX untuk produksi (itu `pencipta-bgm-sfx`), dan **tidak** menilai QC produksi kami sendiri (itu gerbang produksi masing-masing). Keluarannya adalah *pengetahuan tentang referensi* + resep rekreasi — jembatan ke skill produksi, bukan penggantinya.

**Catatan kejujuran rantai (2026-12-02):** konsumen resep lapis (6) — `casting-suara` dan `pencipta-bgm-sfx` — adalah skill yang **belum terbit** sebagai repo publik. Sampai mereka terbit, resep dari skill ini berakhir sebagai laporan (dikonsumsi manual oleh produksi), bukan serah terima antar-repo. Titik masuk resmi di sisi penulis naskah ada di script-forge §9 (laporan analisis sebagai bahan penulisan).

Prinsip yang mengikat seluruh skill:

1. **Angka dan timestamp hanya dari alat.** Loudness, durasi, jeda, tempo kata, posisi kejadian — semuanya dari keluaran ffmpeg/ASR/pengukuran yang dicatat namanya. Tidak ada timestamp dari ingatan menonton, tidak ada angka dari kesan.
2. **Setiap klaim berlabel.** `[TERBUKTI-AUDIO]` = terukur alat dari trek audio (nama alat + timestamp tercatat); `[TERBUKTI-TRANSKRIP]` = dari transkrip bertimestamp (sumbernya dilabeli); `[INFERENSI]` = tafsir/penalaran yang ditopang bukti di atasnya (sumber pendengarannya satu dari (a)–(c) prinsip 7); `[TIDAK TERUKUR]` = besaran yang relevan tetapi tidak bisa diukur di lingkungan ini — ditulis sebagai celah, tidak dikarang.
3. **Kejujuran pemisahan lapis.** Masukan lazimnya adalah **mix final**, bukan stem. Dari mix, pemisahan VO/BGM/SFX sebagian adalah pengukuran (jeda, level, spektrum) dan sebagian inferensi (alat klasifikasi, Gemini, atau telinga manusia — prinsip 7). Laporan wajib menyatakan sejak lapis (0) apa yang benar-benar terpisah, apa yang diperkirakan, dan apa yang tidak bisa diputuskan dari mix. Atribusi bunyi yang ragu ditulis ragu.
4. **Identifikasi bukan tebakan.** Judul trek musik, nama pustaka SFX, dan identitas penutur **tidak pernah** ditulis sebagai fakta dari pendengaran semata. Identifikasi hanya sah dengan bukti pendukung: teks layar, kredit, deskripsi video, atau pengenalan trek yang bisa dirujuk — dan tetap dilabeli sumbernya. Tanpa bukti: deskripsikan bunyinya, jangan namai asalnya.
5. **Tafsir ditopang angka.** Karakter suara ("hangat", "tegas"), mood musik, dan fungsi SFX adalah `[INFERENSI]` — dan setiap inferensi wajib menunjuk angka/bukti yang menopangnya (tempo, pitch median, energi, posisi terhadap beat). Inferensi tanpa penopang tidak ditulis.
6. **Yang tidak terukur adalah hasil juga.** Pitch tanpa alat pitch, pemisahan stem tanpa alat pisah, WPM tanpa transkrip yang lolos spot-check — semuanya dicatat di lapis (7) sebagai celah dengan sebabnya, bukan ditutup-tutupi atau diisi perkiraan.
7. **Agen tidak mendengar.** Setiap "dengar" di skill ini berarti salah satu dari: (a) keluaran alat klasifikasi/deteksi yang dinamai, (b) cross-check Gemini native atas audio (izin user; pagar anti-karang seperti `cross-check-gemini.md` video-analyzer), berlabel `[INFERENSI (Gemini)]`, atau (c) telinga manusia yang dinamai di Basis bukti (lapis 0). Tanpa salah satunya: `[TIDAK TERUKUR]` (perbaikan C4/A6, 2026-12-03).

## Pipeline analisis

### Tahap 0 — Ingest & ekstrak

1. Catat sumber persis: berkas/URL, durasi (ffprobe), kanal audio, codec, sample rate. Angka ini masuk lapis (0).
2. Ekstrak trek audio kerja (ffmpeg, WAV/FLAC mono/stereo sesuai kebutuhan ukur) ke folder kerja analisis; berkas sumber tidak diubah.
3. Nyatakan status lapis sejak awal: **stem terpisah tersedia / hanya mix final**. Bila ada alat pemisah sumber (source separation) yang tersedia dan dipakai, catat alat + versinya dan perlakukan hasil pisahnya sebagai *perkiraan alat* — bukti dari stem hasil pisah dilabeli dan batas artefaknya disebut di lapis (0). Bila tidak ada, seluruh analisis berjalan di atas mix dengan batas §prinsip 3.

### Tahap 1 — Pengukuran dasar mix (untuk lapis 1)

Dari trek audio utuh, dengan ffmpeg (protokol perintah lengkap: `references/protokol-ukur.md`). **Mesin ukur resmi:** `scripts/ukur_audio.py <media> [--transcript <transkrip-bertimestamp>] [--out audio-metrics.txt]` menjalankan ukur loudness + peta jeda + tempo bicara persis menurut protokol itu (ffmpeg + pustaka standar). **Mesin ukur nada pendamping:** `scripts/ukur_nada.py <media> [--out nada-metrics.txt]` mengukur pitch (librosa `pyin`) + tempo ketukan (librosa `beat_track`) — angka berlabel `[T]` sampai dibandingkan dengan referensi manusia (Tahap 2 butir 5). Bukti jalan pertama (2026-12-02): video referensi Fern "How a Pilot Hijacked a Plane" → LUFS-I −14,18 · TP 0,25 dBTP · LRA 5,30 LU · 3 jeda ≥1,5 dtk · tempo 134 WPM dari transkrip 1.592 kata; dua kali jalan menghasilkan keluaran identik.

- **Loudness**: `loudnorm` mode ukur / `ebur128` → integrated LUFS (LUFS-I), true peak (dBTP), LRA (LU).
- **Spektrum kasar** ([T] prosedur manual belum teruji di lapangan (perbaikan C4/A6, 2026-12-03)): energi per pita frekuensi (mis. lewat `astats`/analisis spektral per segmen) — cukup untuk menyatakan mix terang/gelap, bed dominan di pita mana; bukan analisis spektral ilmiah.
- **Peta hening**: `silencedetect` (ambang + durasi minimum dicatat) → daftar hening bertimestamp; hening panjang adalah data (beat, jeda dramatis, ruang musik), bukan cacat otomatis.

### Tahap 2 — Transkrip bertimestamp & pengukuran VO

1. Transkrip dari caption sumber (bila ada dan terverifikasi) atau ASR lokal: **faster-whisper / whisper** dengan timestamp per kata/segmen. Sumber transkrip dilabeli (manual / auto-caption / ASR + model).
2. **Spot-check 3 titik** transkrip terhadap audio; salah dengar yang ditemukan dicatat — WPM dari transkrip yang salah adalah angka yang salah.
3. Hitung: total kata, **WPM keseluruhan**, dan **per segmen** (segmen = bab/unit cerita dari transkrip + peta jeda; batas segmen dinyatakan). Tempo juga dinyatakan sebagai kata/detik untuk jembatan resep (§lapis 6).
4. **Statistik jeda** dari silencedetect yang diselaraskan ke transkrip: jumlah jeda, durasi (median, maks), sebaran per segmen; **setiap jeda ≥1,5 detik ditandai posisinya** (timestamp + kata sebelum/sesudahnya) — bahan lapis (3) laporan.
5. **Pitch & energi per segmen**: energi dari `astats` (RMS per jendela/segmen) — terukur. Pitch kini **TERUKUR** dengan mesin resmi `scripts/ukur_nada.py` (librosa `pyin`: median F0 + rentang persentil 10–90; tempo ketukan dari `beat_track` di skrip yang sama) — tetapi angkanya berlabel **`[T]`** (terukur alat, belum teruji) **sampai dibandingkan dengan referensi manusia**; sesudah validasi itu, labelnya naik menjadi `[TERBUKTI-AUDIO]`. Bila librosa tidak tersedia di lingkungan pada hari analisis, butir ini kembali `[TIDAK TERUKUR]` dan masuk celah — **jangan** menggantinya dengan kesan "nadanya tinggi/rendah" yang berpakaian angka. Catat nama alat + versi librosa di lapis (0); verifikasi ulang ketersediaannya pada hari analisis adalah bagian dari tahap ini.
6. **Diagnosis karakter trek suara** ([T] prosedur SNR/spektrogram manual belum teruji di lapangan (perbaikan C4/A6, 2026-12-03)): jalankan protokol diagnosis `references/protokol-ukur.md` §9 — statistik level, SNR perkiraan dari celah bebas bicara terpanjang, dan pembacaan spektrogram — lalu putuskan tipe kondisi treknya lewat pohon keputusan di sana (bersih / hiss stasioner / hum / rumble / noise dinamis / loudness terinflasi noise). Hasilnya masuk lapis (2) dan memberi kualifikasi pada semua angka VO: diagnosis mendahului vonis, dan tujuannya melaporkan karakter referensi, bukan memperbaikinya.

### Tahap 3 — Inventaris BGM & SFX dari mix

1. **Segmentasi musik**: ukur + sumber pendengaran (a)–(c) prinsip 7 — tandai rentang waktu musik mulai/berhenti/berganti (posisi dari perubahan energi/spektrum alat; jenis/maksud dari alat klasifikasi, Gemini `[INFERENSI (Gemini)]`, atau telinga manusia yang dinamai; tanpa ketiganya jenisnya `[TIDAK TERUKUR]`) (perbaikan C4/A6, 2026-12-03). Per segmen musik: rentang timestamp, energi relatif, loudness relatif terhadap VO di sekitarnya (pada jendela yang bisa dibandingkan), tempo ketukan terukur dari `ukur_nada.py` (`beat_track` librosa, berlabel `[T]` sampai dibandingkan dengan referensi manusia); bila alat tidak tersedia dan tempo hanya kesan, labeli `[INFERENSI]` tanpa angka palsu. Di dalam tiap trek, petakan juga **seksi-seksinya** (blok energi/tekstur yang berurutan) dan baca kepadatan potong gambar terhadap jenjang musiknya (§Aturan per lapis — Lapis BGM).
2. **Inventaris SFX**: setiap kejadian bunyi non-musik non-suara yang menonjol dicatat bertimestamp dengan jenis **dan fungsi** dari taksonomi dua sumbu (jenis: transisi/whoosh · dampak/impact · ambience/ruang · penekanan angka/momen · bunyi dunia/diegetik · hening yang disengaja; fungsi: gerak · tegangan · tekanan · sentak) — kosakata: `references/kosakata-profil.md`. Kejadian yang meragukan jenisnya dicatat dengan keraguannya.
3. **Relasi terhadap beat**: sejajarkan inventaris dengan transkrip/peta beat — musik naik/turun/hilang di beat apa; SFX jatuh di momen apa. Korelasi posisi adalah `[TERBUKTI-AUDIO]` untuk posisinya, `[INFERENSI]` untuk maksudnya.

### Tahap 4 — Penulisan laporan

Satu berkas per video: `analisis-audio-<slug>.md`, struktur §Format laporan di bawah, urutan lapis tetap (0)–(7). Lapis yang tidak bisa diisi (mis. tidak ada musik sama sekali) ditulis eksplisit sebagai temuan ("tidak ada BGM terdeteksi di seluruh durasi — [TERBUKTI-AUDIO] dari peta energi + klasifikasi/telinga manusia yang dinamai di Basis bukti"), bukan dihilangkan diam-diam.

## Format laporan

```markdown
# Analisis Audio — <judul video> (<kanal/sumber>)

## (0) Basis bukti & batas
- Sumber: <berkas/URL> · durasi <dtk> · audio: <kanal/codec/sample rate> [TERBUKTI-AUDIO]
- Status lapis: <stem terpisah / mix final saja> · alat pisah bila ada: <nama+versi / tidak ada>
- Alat ukur: <ffmpeg versi, ASR + model, alat pitch / tidak tersedia>
- Batas: <apa yang tidak bisa diputuskan dari mix ini; artefak pisah bila ada>

## (1) Angka dasar mix (terukur)
- Loudness: <LUFS-I> LUFS · TP <dBTP> dBTP · LRA <LU> LU [ffmpeg <mode>]
- Vonis loudness: <skala 6 tingkat — PASS/CLOSE/ALMOST/WARN/FAR/FAIL — terhadap standar
  yang disebut namanya (baku: normalisasi YouTube ≈ −14 LUFS-I); vonis TP terpisah>
  (standar + skala: protokol-ukur §10). **Wajib dua konteks tertulis:** (a) standar
  pembanding yang dipilih, dan (b) target loudness produksi asal berkas bila diketahui
  (dari tabel standar lintas-skill: mis. −18 LUFS untuk keluaran stickman/clipper
  K1–K8, −16 untuk K9). Berkas yang memang bertarget −18 dinilai pertama-tama terhadap
  −18; selisihnya dari −14 adalah fakta normalisasi platform, **bukan** vonis FAR.
- Spektrum kasar: <energi per pita — ringkas>
  [T] prosedur spektrum manual belum teruji di lapangan (perbaikan C4/A6, 2026-12-03)
- Peta hening: <jumlah hening ≥ ambang> · terpanjang <dtk> di <mm:ss>
- Durasi bicara vs non-bicara: <dtk / %> [dari transkrip + silencedetect]
- Metrik bunyi terukur sebagai ukuran keberhasilan create (% durasi bermusik, SFX per menit, jeda struktural ≥1,5 dtk): **tertunda** — butuh pengklasifikasi (A-2 PANNs) yang belum dibangun; sampai ada, tulis `[TIDAK TERUKUR]` (jeda ≥1,5 dtk sudah terukur lewat silencedetect, butir peta hening) (perbaikan C4/A6, 2026-12-03)

## (2) Lapis voice-over
- Tempo: <kata/dtk> (<WPM> WPM) keseluruhan [TERBUKTI-TRANSKRIP] · per segmen: <tabel segmen: rentang · kata · WPM>
- Jeda: <jumlah · median · maks> · jeda ≥1,5 dtk: <daftar posisi + konteks kata>
- Pitch per segmen: <median/rentang [alat: librosa pyin via ukur_nada.py — [T] sampai dibandingkan referensi manusia]> / [TIDAK TERUKUR bila alat absen]
- Energi per segmen: <RMS relatif per segmen>
- Diagnosis karakter trek suara: <tipe dari pohon keputusan protokol-ukur §9 —
  bersih / hiss stasioner / hum / rumble / noise dinamis> · SNR perkiraan <dB>
  (jendela bebas bicara vs bicara) · kualifikasi yang diberikannya ke angka di atas
- Profil narator/penutur: [INFERENSI ditopang angka di atas] <register & karakter —
  kosakata references/kosakata-profil.md>
- Konsistensi penutur: <satu suara konsisten antar segmen / terasa beberapa — bukti
  angka + sumber (a)–(c) prinsip 7; kasus yang dicari: pergantian batch/tool di tengah>
- Penutur dialog (bila ada): <pembedaan per penutur + batas kejujuran diarization>
- Emosi & penyampaian per segmen: <dominan + bocor (kerangka emosi campuran) — [INFERENSI];
  perubahan tempo/volume di klimaks vs eksposisi — dari angka per segmen>

## (3) Lapis BGM
- Inventaris segmen musik: <tabel: rentang timestamp · karakter terukur · mood [INFERENSI]>
- Seksi lagu: <peta seksi bertimestamp per trek — blok energi/tekstur yang berurutan
  (pembuka, pengisi, puncak, penutup atau sebutan deskriptif setara) + titik gantinya>
- Kepadatan potong terhadap musik: <potongan gambar jatuh di tingkat mana — seksi /
  downbeat / beat; jenjang yang diikuti per bagian video (aturan §Lapis BGM di bawah)>
- Tag klasifikasi (bila alat klasifikasi audio benar-benar dijalankan): <mood/genre/
  instrumen dari keluaran alat + nama alatnya> / [TIDAK TERUKUR — alat belum terpasang]
- Pola penempatan: <kapan musik masuk/naik/turun/hilang vs beat cerita>
- Loudness relatif terhadap VO: <selisih pada jendela bersih bila terukur / TIDAK TERUKUR>
- Identifikasi trek: <hanya bila ada bukti: teks layar/kredit/deskripsi — atau "tidak teridentifikasi">

## (4) Lapis SFX
- Inventaris kejadian: <tabel: timestamp · jenis × fungsi · deskripsi bunyi · kaitan ke beat>
- Motif berulang: <jenis/kejadian yang jadi pola>
- Hening yang disengaja: <posisi + konteks beat>

## (5) Relasi & mix
- Keseimbangan VO vs bed: <selisih dB terukur pada segmen bersih / TIDAK TERUKUR>
- Bukti ducking: <bed turun saat VO masuk — perbandingan level jendela bicara vs
  non-bicara; ada/tidak teramati + angkanya>
- Tabrakan & penelanan: <momen satu lapis sengaja menelan lapis lain + posisi>
- Hening lintas lapis: <hening total vs hening VO-saja — bedakan>

## (6) Resep rekreasi (per lapis)
- VO → untuk casting-suara: <jenis/profil suara target, tempo target kata/dtk,
  aturan penempatan jeda, karakter prosesing yang terdengar>
- BGM → untuk pencipta-bgm-sfx: <kelas trek yang harus dicari (mood/energi/tempo),
  pola penempatan, target level relatif terhadap VO>
- SFX → untuk pencipta-bgm-sfx: <kelas bunyi per jenis kejadian, kepadatan per menit,
  posisi wajib (transisi/klimaks/angka)>
- Konteks rute produksi rumah: <papan suara terkunci — narator per seri Helio,
  satu tokoh satu tool, beda tool antar tokoh — disebut sebagai konteks eksekusi
  resep, bukan doktrin skill ini>

## (7) Celah & temuan kunci
- Celah: <butir [TIDAK TERUKUR] + sebabnya; klaim yang tidak bisa diputuskan dari mix>
- Temuan kunci: <maks ±6, masing-masing menunjuk lapis buktinya>
```

## Aturan per lapis (yang sering salah)

### Lapis VO

- **Profil narator adalah sintesis, bukan pengukuran.** Register & karakter (hangat/tegas/datar/berwibawa; nada dasar, energi, tempo, tekstur — lima sumbu kosakata `casting-suara`) ditulis `[INFERENSI]` dan wajib menunjuk angka tahap 2: tempo per segmen, pitch median (bila terukur), energi. Profil tanpa penopang angka tidak ditulis.
- **Konsistensi penutur diperiksa aktif, bukan diasumsikan.** Bandingkan segmen awal–tengah–akhir: perubahan tempo/pitch/energi yang meloncat di batas segmen bisa berarti pergantian batch, tool, atau penutur sungguhan. Kasus acuan rumah: narasi produksi kami sendiri pernah tercampur batch lama+baru sehingga satu narator terdengar seperti beberapa orang — pola itulah yang dicari tandanya di referensi (dan ketiadaannya juga temuan). Vonisnya tetap `[INFERENSI]` dari gabungan angka + sumber (a)–(c) prinsip 7; jangan mengklaim kepastian identitas penutur dari mix.
- **Dialog & diarization — batas kejujuran.** Tanpa alat diarization yang benar-benar dijalankan, pembedaan penutur bertumpu pada label transkrip + sumber (a)–(c) prinsip 7; nyatakan itu. Jumlah penutur ditulis sebagai perkiraan berlabel, bukan hitungan pasti. Bila alat diarization tersedia dan dipakai, catat alatnya dan perlakukan label penuturnya sebagai keluaran alat (bisa salah — spot-check tetap wajib).
- **Emosi per segmen memakai kerangka emosi campuran** (script-forge §6.5): **dominan + bocor** — dominan menentukan kesan permukaan segmen, bocor terasa lewat getar/napas/tempo. Keduanya `[INFERENSI]`; yang terukur hanyalah perubahan tempo/volume/pitch yang menopangnya, dan keduanya dilaporkan terpisah supaya pembaca tahu mana angka, mana tafsir.
- **Peta jeda dibaca terhadap beat, bukan sebagai daftar kering.** Setiap jeda ≥1,5 detik dijawab: jatuh sebelum apa / sesudah apa (pengungkapan, angka, pergantian bab, pukulan emosi). Jeda di tengah kalimat wajar dan jeda struktural dibedakan.

### Lapis BGM

- **Karakter terukur dulu, mood kemudian.** Rentang, energi, loudness relatif, dan tempo perkiraan (bila terukur) adalah isi utama; label mood/genre ("orkestral tegang", "piano melankolis") adalah `[INFERENSI]` satu baris yang menunjuk karakter itu.
- **Pola penempatan adalah temuan khas lapis ini**: musik yang hilang di bawah dialog rapat lalu muncul di jeda, musik yang berhenti tepat sebelum pengungkapan, bed yang berganti mengikuti bab — pola-pola ini dicatat dengan timestamp beatnya, karena di situlah resep penempatannya untuk rekreasi.
- **Seksi lagu dipetakan, bukan hanya treknya.** Di dalam satu trek, bedakan blok-blok yang berurutan (pembuka, pengisi, puncak, penutup — atau sebutan deskriptif setara bila bentuk lagunya tidak baku) dari perubahan energi/spektrum alat + sumber (a)–(c) prinsip 7, masing-masing bertimestamp. Titik ganti seksi adalah kandidat titik ganti gambar yang paling kuat, dan resep rekreasi mewarisinya.
- **Kepadatan potong dibaca sebagai jenjang.** Potongan gambar terhadap musik selalu jatuh di salah satu dari tiga tingkat: **seksi** (paling jarang), **downbeat** (awal bar), **beat** (tiap ketukan). Baca jenjang mana yang diikuti tiap bagian video dengan urutan kesetiaan: potongan jarang cenderung setia ke seksi → downbeat → beat; potongan sedang ke downbeat → beat → seksi; potongan rapat ke beat → downbeat → seksi. Jenjang yang dilaporkan adalah yang benar-benar cocok dengan timestamp potong (dari peta shot `video-analyzer` bila ada) terhadap titik musiknya — bukan kesan ritmis. Titik beat kini terukur dari `ukur_nada.py` (librosa `beat_track`, berlabel `[T]` sampai dibandingkan dengan referensi manusia); titik downbeat tidak diukur alat itu — bila downbeat tidak terukur, tingkat downbeat ditulis `[TIDAK TERUKUR]` dan jenjang dinilai pada tingkat yang benar-benar terukur.
- **Tag mood/genre/instrumen berbasis klasifikasi — bila alatnya jalan.** Penandaan semantik trek (mood, genre, instrumen) yang berasal dari model klasifikasi audio (kelas CLAP/PANNs) adalah keluaran alat dan dicatat dengan nama alatnya. Di lingkungan saat skill ini ditulis, alat klasifikasi itu **belum terpasang** — jadi selama belum benar-benar dijalankan pada hari analisis, tag semacam itu tetap `[INFERENSI]` dari dengar (satu label utama per §kosakata) atau `[TIDAK TERUKUR]`; jangan menulisnya seolah hasil model.
- **Cache analisis diikat ke sumbernya.** Hasil ukur satu trek disimpan sebagai cache berkas analisis; cache hanya sah selama berkas sumbernya tidak berubah (durasi/ukuran/hash sama). Sumber berubah = analisis basi = ukur ulang, dan status cache dinyatakan di lapis (0). Rencana rekreasi (lapis 6) selalu merujuk cache yang masih sah itu, bukan salinan angka dari laporan lama.
- **Identifikasi trek**: hanya dari bukti di luar pendengaran (kredit akhir, deskripsi, teks layar, keterangan kanal). Menebak judul/komposer dari bunyi = pelanggaran §prinsip 4, sekalipun tebakannya terasa yakin.

### Lapis SFX

- **Fungsi mengalahkan nama.** Yang dicatat pertama adalah fungsi kejadian terhadap beat (menandai transisi, memukul klimaks, mengisi ruang, menekankan angka); deskripsi bunyinya kedua; asal bunyinya tidak ditebak. Fungsi dicatat dari taksonomi fungsi empat kelompok (gerak · tegangan · tekanan · sentak) di samping jenis bunyinya — dua sumbu, `references/kosakata-profil.md` §4.
- **Ambience adalah SFX juga.** Bunyi ruang/dunia yang berjalan di bawah adegan (hujan, keramaian, mesin) dicatat sebagai kejadian berentang, bukan hanya bunyi sesaat.
- **Hening yang disengaja masuk inventaris** bila posisinya bermakna terhadap beat (semua lapis berhenti / VO berhenti tetapi ruang tetap hidup — bedakan keduanya, kaitkan lapis 5).

### Lapis relasi & mix

- **Selisih VO–bed hanya dari jendela bersih**: segmen VO-tanpa-musik dan segmen musik-tanpa-VO yang berdekatan, atau stem hasil pisah (dengan label perkiraannya). Bila tidak ada jendela yang bisa dibandingkan, tulis `[TIDAK TERUKUR]` — jangan mengutip selisih dari kesan dengar. [T] prosedur ducking manual belum teruji di lapangan (perbaikan C4/A6, 2026-12-03).
- **Ducking dibuktikan, bukan dirasakan**: bandingkan level bed pada jendela bicara vs jendela jeda di segmen musik yang sama; penurunan yang konsisten = bukti; bed yang memang ditulis pelan sejak awal bukan ducking.

## Antarmuka

Masukan skill ini:

- **Video/audio referensi** (berkas atau URL + trek audionya) — objek bedah.
- **Dari `video-analyzer`** (bila video yang sama sudah dibedah): peta shot/beat + transkripnya boleh dipakai sebagai bahan awal — tetapi angka audio di skill ini **diukur sendiri**; angka lapis (4) video-analyzer tidak disalin sebagai angka skill ini.
- **Dari `script-analyzer`** (bila ada): struktur/bab naskah sebagai kerangka segmen — batas segmen laporan ini tetap dinyatakan sendiri.

Keluaran skill ini menjadi masukan bagi:

- **`casting-suara`**: profil VO target dari lapis (6) — bahan casting produksi rekreasi (pemilihan & kuncinya tetap doktrin skill itu).
- **`pencipta-bgm-sfx`**: kelas trek + kelas bunyi + pola penempatan + target level relatif dari lapis (6) — bahan daftar cue dan pencarian pustaka (lisensi & jalurnya tetap doktrin skill itu).
- **`script-forge` / riset format**: pola tempo & jeda referensi sebagai bahan kalibrasi target naskah (pace rumah 2,3–2,4 kata/dtk adalah lock produksi kami; angka referensi dilaporkan apa adanya, tidak dipaksakan cocok).

Yang **bukan** urusan skill ini: bedah visual/storyline (itu `video-analyzer` / `script-analyzer`), produksi dan QC suara produksi kami, serta identifikasi trek/persona di luar bukti (pengenalan wajah/suara biometrik tidak dipakai sama sekali).

## Yang dilarang

1. **Mengarang angka atau timestamp** — semua nilai dari keluaran alat yang dicatat; yang tidak terukur ditulis `[TIDAK TERUKUR]` beserta sebabnya.
2. **Menulis identifikasi sebagai fakta dari pendengaran** — judul trek, nama pustaka SFX, identitas/jumlah pasti penutur: tanpa bukti pendukung (§prinsip 4), semuanya deskripsi atau `[INFERENSI]` berlabel.
3. **Menyembunyikan batas mix** — melaporkan atribusi lapis dari mix final seolah-olah stem terpisah, atau tidak menyatakan status lapis di lapis (0).
4. **Inferensi tanpa penopang** — karakter suara, mood, fungsi, maksud penempatan: wajib menunjuk angka/timestamp buktinya atau tidak ditulis.
5. **Menyalin angka dari lapis (4) `video-analyzer`** sebagai angka laporan ini — skill ini mengukur sendiri atau melabeli sumbernya dengan jujur.
6. **Menduplikasi doktrin produksi** — lapis (6) adalah resep dan jembatan; aturan casting, kunci voice sheet, lisensi musik/SFX, dan mixing produksi tetap milik `casting-suara`, `pencipta-bgm-sfx`, dan skill produksi.
7. **Menghilangkan lapis yang kosong** — ketiadaan BGM/SFX/jeda panjang adalah temuan yang ditulis, bukan bagian yang dilompati.

## Sumber & hubungan skill

- **Pola presisi & format angka dasar audio**: `video-analyzer` (label bukti, Angka dasar, Tahap 3 metrik audio: loudnorm/ebur128, silencedetect, transkrip terlabel + spot-check 3 titik) — skill ini adalah pendalaman lapis (4)-nya khusus audio, dengan pipeline ukur sendiri (`references/protokol-ukur.md`).
- **Kosakata profil suara**: `casting-suara` (lima sumbu: fungsi, usia, jenis kelamin, watak→nada/energi/tempo/tekstur, register) — dipakai sebagai kosakata lapis (2), bukan sebagai prosedur casting.
- **Kerangka emosi**: `script-forge` §6.5 + `references/dialog-subtitle-kartu.md` (emosi campuran dominan + bocor).
- **Taksonomi kejadian SFX**: taksonomi cue `pencipta-bgm-sfx` / doktrin `musik-sfx.md` clipper (whoosh transisi, pop/ding kartu, impact klimaks, penekanan angka, riser) + taksonomi koreografi `video-sound` — dipakai sebagai kosakata jenis di lapis (4) (`references/kosakata-profil.md`).
- **Skill saudara**: `script-analyzer` (bedah teks video yang sama — pasangan laporan), `video-analyzer` (bedah video penuh; lapis audionya ringkas, skill ini versi dalamnya), `pencipta-bgm-sfx` + `casting-suara` (tujuan jembatan resep lapis 6).

### Donor open-source (diserap/disadur 2026-12-02)

Metode donor ditulis ulang dengan kata sendiri ke dalam skill ini; tidak ada kode atau teks donor yang disalin, dan tidak ada repo donor yang dijalankan/dipasang. Registry kandidat lengkap disimpan internal oleh pemilik skill (tidak diterbitkan bersama repo ini).

- **clean-audio** — sub-skill dari `hassancs91/claude-youtube-editor` (MIT) — **DISERAP**: protokol diagnosis suara berbasis pengukuran (astats/ebur128/spektrogram → keputusan berdasar tipe masalah) menjadi `references/protokol-ukur.md` §9 + Tahap 2 butir 6, diarahkan ulang dari "membersihkan" menjadi "mendiagnosis & melaporkan".
- **suggest-sfx** — sub-skill dari repo yang sama (MIT) — **DISERAP**: taksonomi fungsi cue (gerak/tegangan/tekanan/sentak) digabung sebagai sumbu kedua taksonomi jenis SFX + disiplin metadata klip terukur (peak/LUFS) di `references/kosakata-profil.md` §4.
- **audioanalysis** — `andrsnavarro/claude-skill-audioanalysis` (MIT) — **DISERAP**: standar loudness bernama + skala vonis 6 tingkat menjadi `references/protokol-ukur.md` §10, dipakai di lapis (1)–(2).
- **music-intelligence** — skill dari `0xsline/OpenChatCut` (AGPL-3.0) — **DISADUR (SADUR-AGPL, metode saja)**: segmentasi seksi lagu, jenjang kepadatan potong seksi→downbeat→beat, penandaan mood/genre/instrumen berbasis klasifikasi audio, dan cache analisis yang terikat revisi sumber — ditulis ulang sebagai aturan lapis (3). Alat klasifikasinya (CLAP/PANNs) berstatus antre/belum terpasang di lingkungan ini; pelacak ketukan kini tersedia lewat librosa (entri berikutnya) — Beat This sendiri tetap antre.
- **librosa** (ISC) — **DISERAP sebagai alat** (dependensi yang dijalankan, bukan metode yang ditulis ulang): pitch (`pyin`) + tempo ketukan (`beat_track`) lewat `scripts/ukur_nada.py` — menutup celah pitch/tempo yang sebelumnya `[TIDAK TERUKUR]`. Angka keluarannya berlabel `[T]` sampai dibandingkan dengan referensi manusia.
