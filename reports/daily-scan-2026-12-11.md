# Daily music-source scan — 2026-12-11

## Scope and repository baseline
- Compared against the last successful metadata scan recorded on 2026-12-10 (baseline report: `reports/daily-scan-2026-12-10.md`).
- Sources checked: Musicdel, Rozmusic, Musics-fa, Pop-music, Jenab-music.
- Repository: HAMED-NIYAZI/StreameFile, default branch `main`.
- Repository metadata confirms public visibility, default branch `main`, and write permission. The prior baseline report records the inspected repository structure, including a large `downloads/` directory, `downloaded.txt`, `scraper.py`, existing workflow files, and the previous report. No existing content was deleted or overwritten.
- Repository size reported by GitHub: 2,053,357 KB. No audio transfer was attempted.

## Outcome
**Audio files added: 0.** No item had explicit, verifiable rights-holder permission authorizing copying, public hosting, and redistribution of the recording in this public GitHub repository. No MP3 was downloaded, no checksum was computed, and no existing audio file was changed.

## New or newly surfaced entries since the 2026-12-10 baseline

### Musicdel
- «خوش به حالم» — محمد راستگو; page publication date: 20 آذر 1405 (2026-12-11). Source page: https://musicdel.ir/single-tracks/665634/
- The page provides 320/128/64 kbps download links, but the site's notice only says its content/template rights are reserved and copying without source attribution is prohibited. That notice does not grant a public redistribution license for the sound recording.
- Direct audio URL was not fetched or resolved because the rights gate was not passed.

### Rozmusic
Homepage entries dated 20 آذر 1405 (2026-12-11):
- «شهر زرد» — مهیار پسندیده. Source page: https://rozmusic.com/مهیار-پسندیده-شهر-زرد.html
- «عشق ابدی» — مانی ماندگار. Source page: https://rozmusic.com/مانی-ماندگار-عشق-ابدی.html
- «مرسی که هستی» — گرشا رضایی also appears with a 20 آذر listing, but this same title/artist was already recorded in the 2026-12-10 baseline as present on multiple sites; treated as a repeat/relisting, not a newly identified distinct recording.
- Download links are present on the pages, but the site's footer states that site content/template rights are reserved and unauthorized copying may be legally pursued. No recording-level public redistribution license was found. No audio URL was fetched.

### Musics-fa
- «بازی رو باختم» (page title: «آره بازی رو باختم ولی تورو شناختم») — اصغر علیزاده; homepage date: 20 آذر 1405 (2026-12-11). Source page: https://musics-fa.com/download-song/129231/
- The site states that all rights are reserved. Its statements about supporting content owners or paid access do not grant permission to redistribute recordings in a public GitHub repository.
- Direct audio URL was not fetched or resolved because the rights gate was not passed.

### Pop-music
- No entry with a publication date later than the 2026-12-10 baseline was visible on the inspected homepage. The latest dated entries shown were 19 آذر 1405 (2026-12-10) and earlier.
- The footer states that material and intellectual rights belong to Pop-music; no explicit public redistribution license was found.

### Jenab-music
- The homepage was reachable, but its visible listing did not expose dated new music entries after the baseline. No post-baseline publication could be verified.
- The footer states that material and intellectual rights are reserved; no explicit recording-level license authorizing public redistribution was found.

## Direct file URLs, rights and duplicate checks
- Download controls/direct delivery links were visible for some candidate entries, but these are not evidence of permission to redistribute the recordings.
- No direct MP3 URL was collected for an approved item. No file was downloaded.
- Because no item passed the rights gate, checksum comparison and size validation were not performed.
- GitHub's reported repository size is approximately 2.05 GB; no new audio was attempted.

## Access and technical notes
- All five homepages were reachable in the web inspection.
- Musicdel, Rozmusic and Musics-fa exposed entries dated 20 آذر 1405. Pop-music showed no later dated item. Jenab-music did not expose a dated post-baseline item.
- No download or upload errors occurred because no download was attempted.
- Existing scripts and workflows were not executed or modified. The previous report notes that the pre-existing scraper/workflow does not implement the rights-approval gate; it remains outside this run's scope.

## Commit result
- Metadata-only report added; no audio files added.
- No existing files were removed or rewritten.
