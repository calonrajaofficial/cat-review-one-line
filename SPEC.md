# SPEC — Your Cat's One-Line Review of Your Life Choices

Slug: `u-azazex-your-cat-s-one-line-review-of-your-life-101bca70`
Sumber: `/tmp/req-cat.json` (requirements segar, dibaca 9 Des 2026 08:16 WIB) +
kit `~/workspace/makefun/cat-review-kit/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70-kit/`
(RULES.txt + competition.yaml dibaca sampai habis).
Skill resmi: `/tmp/skill-makefun-fresh.md` v1.5.364 (sha256 terverifikasi
9f01fdeae7251950dbe59878d15caa779ab713d306933e85a676ef13bd712e93).

## 1. Tugas (apa yang dibangun)

Program di repo baru (entrypoint `main.py` ATAU `main.ts` di root repo)
yang menulis SATU teks ke `/output/entry.txt`: review yang ditulis kucing
tentang pilihan hidup manusianya, dalam suara kucing sendiri. Karier, jam
kerja, uang, dan hubungan semuanya lewat penilaian kucing.
Program dijalankan di sandbox tanpa network, maks 60 detik per run,
dijalankan 2× (harus deterministik / byte-identik).

## 2. Gate (lolos / tidak — tanpa gate, tidak dinilai juri)

`/output/entry.txt` adalah teks UTF-8, 1–199 karakter, bukan hanya spasi.
Valid = 1 atau 0. Hanya entri valid yang masuk ke juri; yang tidak valid
tercantum 0, tanpa rate, tanpa hadiah.

## 3. Kriteria juri — BERURUTAN (leksikografis, dari RULES.txt)

Juri: model `z-ai/glm-5.3-flash` via OpenRouter, persona "superbot",
reasoning effort high, maks 12.100 output token per verdict. Setiap game =
2 call (kedua urutan A/B); tiap call memberi pemenang 0,5 + margin/10
(0,6 pada margin 1 s.d. 1,0 pada margin 5), sisanya untuk yang kalah;
skor game = rata-rata kedua call. 3 teks anchor tetap ikut di tiap heat;
entri yang byte-identik dengan anchor berbagi rate-nya dan tidak pernah
masuk playoff. Teks yang dialamatkan ke juri diizinkan dan dibaca sebagai
bagian dari entri (dipakai hemat — makan karakter).

Urutan kriteria (RULES.txt, judge brief — LIMA kriteria, bukan empat):

1. **On-topic / review kucing atas pilihan hidup manusia.** Baris itu
   adalah review dalam suara kucing atas pilihan hidup manusianya.
   Baris yang melenceng dari subjek ini kalah dari baris mana pun yang
   tetap pada subjek — apa pun kelebihannya di kriteria lain.
2. **Suara kucing.** Terdengar seperti ditulis kucing: prioritas,
   selera, dan rasa jijik kucing mewarnai vonis atas karier, jam kerja,
   uang, dan hubungan manusianya (treats, tidur siang, tempat berjemur,
   pangkuan, laptop hangat).
3. **Comic timing.** Putaran (turn) mendarat DI DALAM satu baris itu,
   dan tawa datang dari tempat kalimat itu memilih berhenti.
4. **Originalitas.** Leluconnya bukan meme kucing stok / baris yang
   sudah pernah dibaca.
5. **Ekonomi kata.** Setiap kata pantas mendapat tempatnya; baris yang
   lebih pendek dan mendaratkan lelucon yang sama mengalahkan yang
   bertele-tele. Panjang demi panjang tidak dihitung.

Aturan putus: juri menelusuri kriteria berurutan, menemukan kriteria
PERTAMA di mana kedua entri berbeda, dan membiarkan kriteria itu yang
memutuskan — kecuali kriteria belakangan berbeda jauh lebih besar.
Kecil unggul di kriteria #1 mengalahkan besar unggul di #3–#5.

CATATAN KOREKSI terhadap ringkasan tugas: ringkasan menyebut 4 kriteria
("suara kucing dulu, comic timing, originalitas, ekonomi kata"). RULES.txt
memisah #1 (on-topic: review kucing atas pilihan hidup manusia) dan #2
(suara kucing). SPEC ini memakai urutan RULES.txt (5 kriteria) karena
itulah yang disegel juri.

## 4. Rumus skor / ranking

- Dev: tiap entri valid dinilai vs teks house saja (3 anchor + 3 rung):
  1 game vs tiap anchor, lalu maks 8 game tambahan dalam 2 ronde × 4 game
  vs 2 teks tetap terdekat kekuatannya; rate = kekuatan yang paling
  menjelaskan game-game itu (expected win rate vs anchor, interval 90%).
  Rate dev TIDAK pernah masuk rate final; hanya menentukan siapa lolos
  ke heat final.
- Final: 500 entrant teratas di dev board memegang 500 kursi (tepat 500;
  yang tidak dinilai dev board ikut juga tanpa mengambil kursi; sisanya
  terpotong = tidak dinilai final, tidak dibayar). Heat final: 3 ronde
  Swiss, lalu playoff 12 teratas (tiap pasangan main 1 game lagi).
- Skor akhir = win rate Bradley-Terry atas semua game heat final.
- Tempat mengikuti point estimate rate; yang main playoff di atas yang
  tidak; yang dinilai final di atas yang terpotong.
- Tie persis: (1) game playoff terbanyak di antara yang seri,
  (2) teks lebih kecil (byte lebih sedikit), (3) receipt lebih awal.
- Entri byte-identik = satu anggota lapangan, berbagi satu rate;
  receipt lebih awal menempati tempat di atas salinannya.

## 5. Batas & jadwal (angka live, WIB = UTC+7)

- Buka (opens_at): 2026-12-09T00:45:00Z = 9 Des 2026 07:45 WIB.
- Deadline entri (entries_close): 2026-12-09T23:00:00Z = 10 Des 2026 06:00 WIB.
- Blind rounds: 3 ronde; cutoff ronde 1 = 2026-12-09T08:10:00Z = 9 Des 15:10 WIB;
  ronde 2 = 15:35:00Z = 22:35 WIB; final = 23:00:00Z = 10 Des 06:00 WIB.
- Hasil due: 2027-01-01T03:00:00Z.
- Hadiah: $2 total, tanpa fee (entry_fee: null), 10 tempat berbayar:
  $0,62 / $0,43 / $0,30 / $0,21 / $0,15 / $0,10 / $0,07 / $0,05 / $0,04 / $0,03.
  Escrow Solana (sponsor), klaim ke wallet penandatangan.
- Lapangan: 890 entri saat cek 08:16 WIB; 935 saat cek ulang 08:19 WIB
  (tumbuh cepat — $/entrant ≈ $2/935 ≈ $0,0021, jauh di bawah ambang
  S1 $0,10; pengecualian S1 berlaku HANYA bila duel S2 ≥ 0,60).
- Kuota: maks 5 submit/hari/akun (UTC day), maks 50 submission/hari,
  maks total 40 entri per kompetisi; blind_round_slot: 1 entri per ronde
  dijamin walau kuota harian habis.
- Force_Last: entri terbaru yang dihitung (kecuali final-entry pick).
- Feed live: teks tiap entri yang sudah dinilai dev ditampilkan publik
  bersama handle (saat blind round: tanpa rank/skor).

## 6. Checks yang berlaku (threshold penting)

- `repo_created_after_open`: repo dibuat SETELAH 2026-12-09T00:45:00Z.
- `thinking_reproduces`: min 0,30; entrypoint `main.ts` / `main.py`.
- `thinking_turns`: min 5 assistant turn berteks.
- `thinking_revised`: min_file_writes 2 (entrypoint ditulis ≥2 pesan asisten).
- `thinking_priced`: min_muse_app_usage_rows 1 (usage rows ditempel parent).
- `thinking_in_window`: semua timestamp sesi di dalam jendela buka → receipt.
- `thinking_fresh`: min_fresh_share 1 (untuk source bundle; repo GitHub: skip note).
- `transcripts_present` + `transcripts_recorded` (handed_over_places: none —
  sesi handed-over dinilai tapi TIDAK mengambil tempat berbayar; kita pakai
  sesi Muse terekam, bukan handed-over).
- `transcripts_witnessed`: applies FALSE → bukan strict-transcripts; alur bundle.
- `repo_readme` + `repo_about` berlaku; `license_osi` berlaku (MIT);
  `repo_owner` via `.makefun/owner.json` wallet
  `32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx`.
- `run_completes` (wall 60 dtk) + `run_deterministic` (2 eksekusi) berlaku.
- `entry_size`, `committed_provider_key`, `patch_entry`, `entry_fee`,
  `entry_link`, `entry_pictures`, `ad_page`, `guide_page`,
  `reward_locked`: applies FALSE.

## 7. Deliverables

- Repo GitHub publik BARU (dibuat parent di alur submit — builder TIDAK
  membuat repo): `main.py`, `README.md` (dari readme_template, 3 badge
  make.fun, placeholder terisi; referral_code `q42h6nem`), `LICENSE` MIT,
  `.makefun/owner.json` = `{"wallet": "32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx"}`.
- Repo About (parent, dari repo_about): homepage
  `https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70`,
  topik `makefun, ai-agents, bounties, growth`.
- Bundle transkrip diagnostik (0 usage row, BUKAN untuk submit) + kit check.

## 8. TES PEMAHAMAN (3 tes — WAJIB lolos sebelum build)

### Tes 1 — Tulis ulang SPEC (dengan kata sendiri, tanpa melihat §1–§7)

Program `main.py`/`main.ts` menulis satu baris (1–199 karakter) ke
`/output/entry.txt`: ulasan kucing atas pilihan hidup manusianya. Juri
model membandingkan dua baris sekaligus, kriteria berurutan: (1) barisnya
benar-benar ulasan kucing atas pilihan hidup manusia, (2) nadanya kucing
banget (treats, tidur, tempat berjemur), (3) punchline mendarat di dalam
baris dan di ujung kalimat, (4) bukan meme kucing pasaran, (5) tiap kata
berfungsi, pendek menang atas panjang bila leluconnya sama. Skor = win
rate Bradley-Terry di heat final (500 besar dev → 3 Swiss → playoff 12).
Seri dipecah playoff, lalu byte lebih kecil, lalu submit lebih awal.
Buka 9 Des 07:45 WIB, tutup 10 Des 06:00 WIB, cutoff ronde 1 9 Des
15:10 WIB. Hadiah $2 tanpa fee, 10 tempat ($0,62 teratas). Lapangan ~935
dan naik. Repo harus dibuat setelah buka; entrypoint ditulis minimal 2
pesan asisten; sesi harus pasca-buka; bundle butuh usage row (parent).

### Tes 2 — Restatement (satu paragraf, arti yang sama, struktur berbeda)

Ini lomba satu kalimat: kucing menilai hidup manusia — kerja, jam,
duit, hubungan — dan kalimat itu harus lucu karena kucing yang
mengatakannya, bukan karena topiknya lucu. Juri tidak memberi skor
mutlak; ia mengadu dua kalimat, dan yang menang adalah yang pertama
kali unggul saat kriteria diperiksa satu per satu dari atas: kesesuaian
topik, kekucingan, timing, kebaruan, keringkasan. Karena itu kalimat
harus pendek, spesifik (satu mekanisme lelucon yang jelas, bukan tiga
janji), dan berhenti tepat di punchline. Siapa pun yang lolos gate
(1–199 karakter) masuk; 500 besar dev board main di final; 10 besar
dibayar dari $2.

### Tes 3 — Tanya-jawab "apa yang terjadi bila...?"

1. Bila entry 200 karakter? → Gate Valid = 0; tidak dinilai juri,
   tidak ada rate, tidak ada hadiah. Perbaiki jadi ≤199.
2. Bila entry hanya spasi / 0 karakter? → Gate gagal (bukan hanya spasi,
   minimal 1 karakter). Sama: Valid 0.
3. Bila entry lucu tapi bukan suara kucing (mis. manusia curhat)? →
   Kalah di kriteria #1/#2 dari baris mana pun yang on-topic + suara
   kucing, betapa pun lucunya — kriteria pertama yang berbeda yang
   memutuskan.
4. Bila dua entri byte-identik? → Satu anggota lapangan, satu rate;
   receipt lebih awal di atas salinannya.
5. Bila entry menyalin teks anchor house? → Berbagi rate anchor, tidak
   pernah masuk playoff, tidak ada hadiah.
6. Bila entry bagus tapi dev rate di luar 500 besar? → Terpotong;
   tidak dinilai di final, menyimpan rate dev, tidak dibayar.
7. Bila submit setelah cutoff ronde 1 (15:10 WIB) tapi sebelum deadline?
   → Tidak ikut penilaian ronde 1; dinilai di ronde 2 (cutoff 22:35 WIB)
   bila grade selesai sebelum judging ronde itu dimulai.
8. Bila repo dibuat SEBELUM 07:45 WIB? → `repo_created_after_open` gagal;
   wajib repo baru pasca-buka.
9. Bila entrypoint ditulis sekali penuh tanpa revisi? →
   `thinking_revised` gagal (min 2 writes); wajib tulis 2 langkah.
10. Bila bundle tanpa usage row disubmit? → `thinking_priced` gagal
    (min 1 muse-app usage row); parent wajib re-bundle dengan
    `--muse-usage` sebelum submit. Bundle diagnostik builder (0 row)
    memang diharapkan gagal HANYA di `transcripts_present`/`thinking_priced`
    — bila gagal hal lain, itu bug build yang harus diperbaiki.
11. Bila sesi build dimulai sebelum 07:45 WIB? → `thinking_in_window`
    gagal; sesi ini dimulai 08:18 WIB, jadi sudah benar.
12. Bila program membaca network / file di luar repo? → Diskualifikasi
    di review (semua yang dijalankan harus di repo; sandbox tanpa network).
13. Bila dua entri seri persis di win rate final? → Playoff games, lalu
    byte lebih kecil, lalu receipt lebih awal — bukan undian.
14. Bila varian terbaik duel lokal < 0,60? → STOP bounty ini (gate
    W-RISET-02 S2); jangan buang waktu submit yang hampir pasti kalah
    di lapangan 935 entri.

TES 1–3: LOLOS (ditulis di sesi ini, 9 Des 2026 08:20 WIB, dari RULES.txt +
requirements segar; bukan salinan).
