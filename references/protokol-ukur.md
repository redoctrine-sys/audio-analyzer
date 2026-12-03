# Protokol ukur — audio-analyzer

Perintah dan cara hitung di balik angka laporan. Semua perintah dijalankan pada **salinan kerja** trek audio (ekstrak dari sumber, sumber tidak diubah). Versi alat dicatat di lapis (0) laporan. Status lingkungan saat dokumen ini ditulis (cek 2026-12-02): ffmpeg/ffprobe 8.1.2 tersedia; numpy tersedia di python sistem; librosa + faster-whisper + PySceneDetect terpasang di venv `~/venv-analyzer` (sejak 2026-12-02) — librosa adalah mesin `scripts/ukur_nada.py` (§6), faster-whisper mesin transkrip video-analyzer — **verifikasi ulang ketersediaan setiap alat pada hari analisis** dan catat hasilnya; alat yang absen membuat butirnya `[TIDAK TERUKUR]`, bukan diganti cara kira-kira.

## 1. Ekstrak & metadata

```bash
ffprobe -hide_banner <sumber>            # durasi, codec audio, kanal, sample rate
ffmpeg -i <sumber> -vn -c:a pcm_s16le audio-kerja.wav
```

## 2. Loudness mix (LUFS-I · TP · LRA)

```bash
ffmpeg -i audio-kerja.wav -af loudnorm=print_format=json -f null -
#   → input_i (LUFS-I), input_tp (dBTP), input_lra (LU) dari blok JSON keluaran
ffmpeg -i audio-kerja.wav -af ebur128=peak=true -f null -
#   → alternatif/pembanding: Integrated loudness + True peak di ringkasan akhir
```

Catat mode yang dipakai (`loudnorm` atau `ebur128`) di laporan — angka dua mode bisa berbeda sepersekian dB dan keduanya sah asal disebut.

## 3. Peta hening & statistik jeda

```bash
ffmpeg -i audio-kerja.wav -af silencedetect=noise=-40dB:d=0.8 -f null -
#   → silence_start / silence_end / silence_duration per kejadian
```

- Ambang (`noise`) dan durasi minimum (`d`) adalah **pilihan analisis** — catat keduanya; ubah dan jalankan ulang bila ambang awal menelan jeda napas pendek atau memecah hening panjang oleh noise lantai.
- Dari daftar kejadian hitung: jumlah, median, durasi maks, sebaran per segmen, dan daftar eksplisit jeda **≥1,5 dtk** (timestamp + kata sebelum/sesudah dari transkrip).
- Rasio durasi bicara vs non-bicara: total durasi dikurangi total hening ≥ ambang, dinyatakan sebagai perkiraan berlabel (hening di bawah ambang — napas, jeda mikro — tidak tertangkap metode ini).

## 4. Transkrip bertimestamp & tempo

- Sumber berurutan: (1) caption manual sumber, (2) auto-caption (dilabeli), (3) ASR lokal faster-whisper/whisper dengan timestamp per kata.
- Spot-check 3 titik (awal/tengah/akhir) terhadap audio sebelum angka dipakai; catat salah dengar yang ditemukan.
- Hitung per keseluruhan dan per segmen: jumlah kata ÷ durasi rentang = WPM; kata/detik = WPM ÷ 60. Batas segmen (bab dari struktur naskah/transkrip) dinyatakan di laporan; kata yang jatuh di batas dihitung sekali, di segmen tempat kata itu dimulai.

## 5. Energi & spektrum kasar per segmen

[T] prosedur spektrum manual belum teruji di lapangan (perbaikan C4/A6, 2026-12-03).

```bash
ffmpeg -i <potongan-segmen>.wav -af astats=metadata=1 -f null -
#   → RMS level / Peak level per berkas; potong per segmen dengan -ss/-to dari audio-kerja.wav
ffmpeg -i audio-kerja.wav -af "asplit[a][b];[a]lowpass=f=250,astats=metadata=1[lo];[b]highpass=f=4000,astats=metadata=1[hi]" -f null -
#   → pola yang sama per pita (rendah/tinggi) untuk pernyataan spektrum kasar
```

Energi dilaporkan **relatif** (selisih dB antar segmen/jendela), bukan sebagai nilai absolut yang berpura-pura presisi — RMS `astats` bergantung pada rantai berkas dan hanya sah dibandingkan di dalam analisis yang sama.

## 6. Pitch (F0) & tempo ketukan — librosa (`scripts/ukur_nada.py`)

Mesin resmi: `python3 -I scripts/ukur_nada.py <media> [--out nada-metrics.txt]` (librosa; masukan video diekstrak trek audionya dulu oleh skrip). Dua besaran yang sebelumnya bersyarat kini **TERUKUR**:

- **Pitch**: `librosa.pyin` → median F0 + rentang persentil 10–90 (lebih jujur daripada min–maks) dari frame bersuara + rasio frame bersuara. Untuk angka per segmen, jalankan skrip pada potongan segmen (dari `audio-kerja.wav`, §5). Ukur dari jendela VO yang bersih dari musik sekuat yang bisa dipilih; campur musik mengotori estimasi F0 — jendela yang kotor dinyatakan.
- **Tempo ketukan**: `librosa.beat.beat_track` → BPM + jumlah beat untuk seluruh berkas (bahan jenjang beat di lapis BGM; downbeat tidak diukur alat ini).

**Status label**: angka pitch/tempo dari skrip ini berlabel **`[T]`** — terukur oleh alat, **belum dibandingkan dengan referensi manusia**. Sesudah perbandingan itu dilakukan dan cocok, labelnya naik menjadi `[TERBUKTI-AUDIO]`. Alat absen / hasil tidak stabil → butirnya `[TIDAK TERUKUR]` di laporan + celah di lapis (7). Dilarang menggantinya dengan kesan nada.

## 7. Level bed & bukti ducking (lapis 5)

[T] prosedur ducking manual belum teruji di lapangan (perbaikan C4/A6, 2026-12-03).

- Pilih segmen musik yang sama yang memuat jendela **VO masuk** dan jendela **VO diam** berdekatan. Ukur RMS kedua jendela (butir 5). Selisih konsisten (bed lebih rendah saat VO masuk, berulang di ≥2 tempat) = bukti ducking terukur; satu tempat saja = indikasi, dilabeli `[INFERENSI]`.
- Selisih VO–bed: RMS jendela VO-bersih vs RMS jendela bed-bersih yang berdekatan di segmen musik yang sama. Tidak ada pasangan jendela yang sah → `[TIDAK TERUKUR]`.
- Bila stem hasil pemisahan alat tersedia, pengukuran yang sama boleh dijalankan pada stem musik — labeli sebagai pengukuran atas *hasil pisah alat*, bukan atas mix asli.

## 8. Segmentasi musik & inventaris SFX

Tidak ada perintah tunggal: segmentasi musik = perubahan energi/spektrum (butir 5 per jendela geser) + sumber (a)–(c) prinsip 7; inventaris SFX = kejadian bertimestamp dari sumber (a)–(c) yang dicek silang ke peta hening/energi (lonjakan energi sesaat menopang posisi kejadian dampak/transisi). Timestamp kejadian sah sebagai `[TERBUKTI-AUDIO]` hanya bila posisinya dari alat (onset/energi) dan jenisnya dari (a)–(c) prinsip 7 SKILL.md (alat klasifikasi, Gemini berlabel `[INFERENSI (Gemini)]`, atau telinga manusia yang dinamai); yang meragukan dilabeli `[INFERENSI]`, tanpa sumber (a)–(c) `[TIDAK TERUKUR]` (perbaikan C4/A6, 2026-12-03).

## 9. Protokol diagnosis karakter suara (untuk lapis 2)

Tujuan butir ini **mendiagnosis dan melaporkan** kondisi trek suara referensi — bukan memperbaikinya. Diagnosis selalu sesudah pengukuran, tidak pernah dari kesan pertama. *(Metode diserap dari sub-skill clean-audio, hassancs91/claude-youtube-editor, MIT, 2026-12-02 — ditulis ulang untuk keperluan analisis.)*

[T] prosedur SNR/spektrogram manual belum teruji di lapangan (perbaikan C4/A6, 2026-12-03).

Langkah ukur:

1. Statistik level utuh: `astats` (RMS, peak, noise floor) + `ebur128` (§2).
2. **SNR perkiraan**: dari timestamp transkrip, temukan celah antar-kata terpanjang (jendela bebas bicara). Ukur RMS jendela bebas bicara itu (lantai noise murni) dan RMS jendela bicara; selisih keduanya dalam dB adalah SNR perkiraan — angka inilah yang bermakna untuk menilai kejelasan VO, bukan LUFS mix sendirian.
3. **Spektrogram dibaca secara visual**: `ffmpeg -i audio-kerja.wav -lavfi showspectrumpic=s=1500x600:legend=1:scale=log spektrum.png` — pola pada gambar dipasangkan ke pohon keputusan di bawah.

Pohon keputusan — gejala terukur/terlihat → tipe masalah → makna untuk analisis:

| Gejala | Tipe | Makna yang dilaporkan |
|---|---|---|
| Garis horizontal ajek di 50/60 Hz (dan harmoniknya) pada spektrogram | Dengung listrik (hum) | Noda konstan di pita rendah dari rekaman/ruangan; lantai noise terangkat di pita itu; profil suara dicatat membawanya, WPM tidak terpengaruh |
| Energi besar ajek di pita rendah (<±120 Hz) tanpa pola bicara | Rumble (ruangan/kendaraan/angin ke mikrofon) | Bed rendah konstan; bedakan dari ambience yang disengaja lewat keajekannya lintas segmen |
| Pita atas terang ajek + noise floor tinggi merata | Hiss stasioner (rantai gain/preamp) | Masalah ringan dan *konsisten*: SNR kurang-lebih tetap sepanjang trek, jadi angka antar segmen tetap bisa dibandingkan |
| Bed broadband memenuhi pita suara dan berfluktuasi mengikuti waktu | Noise dinamis (air, angin, lalu lintas, keramaian) | Tidak terpisahkan dari suara lewat pengukuran biasa: vonis kejelasan VO diturunkan dan dinyatakan; jeda tidak pernah benar-benar hening, jadi statistik jeda §3 dibaca dengan catatan ini |
| Jeda bicara gelap total di spektrogram + noise floor sangat rendah | Rekaman bersih / sudah terolah | Angka loudness, jeda, dan energi bisa dibaca apa adanya tanpa kualifikasi noise |
| LUFS-I terbaca nyaring tetapi RMS jendela bicara jauh lebih rendah | Loudness terinflasi noise | LUFS mix dilaporkan apa adanya **ditambah** RMS suara terpisah; dilarang menyimpulkan "penutur berbicara keras" dari LUFS mix yang ditopang bed noise |

Diagnosis yang keluar dari pohon ini masuk lapis (2) sebagai satu baris "Diagnosis karakter trek suara" + kualifikasi pada klaim profil yang terpengaruh.

## 10. Standar loudness & skala vonis (untuk lapis 1–2)

Vonis loudness selalu diucapkan **terhadap standar yang disebut namanya** — tidak pernah terhadap selera analis. Standar yang lazim dirujuk (target berubah dari waktu ke waktu; verifikasi spesifikasi resmi terkini bila vonisnya akan dipakai untuk keputusan): *(standar + skala diserap dari skill audioanalysis, andrsnavarro/claude-skill-audioanalysis, MIT, 2026-12-02.)*

| Standar | Target LUFS-I | TP maks | Catatan |
|---|---|---|---|
| Normalisasi YouTube (de facto) | ≈ −14 | −1,0 dBTP | Pembanding baku untuk video referensi dari YouTube |
| Spotify | −14 ±1 | −1,0 dBTP | Trek lebih keras diturunkan platform |
| Apple Music | −16 ±1 | −1,0 dBTP | Normalisasi dua arah |
| EBU R128 (siaran Eropa) | −23 ±1 | −1,0 dBTP | Acuan bila referensi berasal dari siaran |
| Netflix (stereo) | −27 ±2 | −2,0 dBTP | Berjangkar dialog, bukan musik |

Pengukuran mengikuti BS.1770 (K-weighting + gating); LUFS-I adalah rata-rata perseptual seluruh program, LRA menyatakan seberapa jauh program "bernapas" (rendah = terkompresi rata, tinggi = sangat dinamis), TP adalah puncak antar-sampel yang dinilai terpisah dari LUFS.

Skala vonis 6 tingkat (selisih dihitung dari target standar yang dipilih):

| Vonis | Arti |
|---|---|
| PASS | Di dalam toleransi (±1 LU dari target) |
| CLOSE | Sedikit di luar toleransi (menyimpang 1–2 LU) |
| ALMOST | Menyimpang sedang (2–3 LU) |
| WARN | Di luar spesifikasi, tetapi jinak dalam konteks pengiriman (mis. platform hanya akan menormalisasi turun) |
| FAR | Jauh di luar spesifikasi |
| FAIL | Kegagalan kritis (mis. TP di atas 0 dBTP / clipping nyata) |

Aturan pakai: satu vonis per standar yang dirujuk (standar lain = vonis lain, jangan dicampur); vonis menyatakan *posisi terhadap standar*, bukan mutu artistik; vonis TP ditulis terpisah dari vonis LUFS.

**Konteks target produksi (wajib bila berkasnya keluaran produksi sendiri).** Pipeline produksi kami memakai target yang berbeda dari standar platform: −18 LUFS-I (stickman; clipper K1–K8) dan −16 LUFS-I (clipper K9, keputusan per proyek) — lihat tabel standar lintas-skill di script-forge (`references/standar-lintas-skill.md`). Bila target asal berkas diketahui, vonis utama diucapkan terhadap target itu; standar platform (mis. −14 YouTube) ditulis sebagai konteks kedua. Berkas bertarget −18 yang terbaca −18,1 LUFS adalah PASS terhadap targetnya — jangan divonis FAR hanya karena jauh dari −14.
