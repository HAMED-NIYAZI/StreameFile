# Daily music-source scan — 2026-12-10

## Scope and repository baseline
- Compared against the last successful metadata scan: 2026-12-08.
- Sources checked: Musicdel, Rozmusic, Musics-fa, Pop-music, Jenab-music.
- Repository: HAMED-NIYAZI/StreameFile, branch main.
- Repository tree inspected before changes. Existing content includes a large `downloads/` directory, `downloaded.txt`, `scraper.py`, two workflow paths (`.github/workflows/sync_music.yml` and `github/workflows/sync_music.yml`), and the prior report. No existing file was deleted or overwritten.
- The existing scraper is not used in this scan: it crawls many additional domains and downloads MP3s without a rights-approval gate. The existing scheduled workflow invokes it, so it should not be treated as implementing the stricter policy in this report.

## Outcome
**Audio files added: 0.** No newly observed track had an explicit, verifiable rights-holder license permitting copying, public hosting, and redistribution in this public GitHub repository. No MP3 was downloaded or uploaded. No checksum comparison or file-size transfer was needed because no audio qualified.

## Newly visible items since the 2026-12-08 baseline

### Musicdel
Homepage latest list shows entries dated 18–19 Azar 1405 (9–10 Dec 2026), including:
- «اعماق دریا» — یونس بیات; updated 19 Azar 1405. Source: https://musicdel.ir/
- «بزن جنگل کوه لب دریا» — مجید احمدی; 18 Azar 1405. Source: https://musicdel.ir/
- «بارون و ببین» — الشن; 18 Azar 1405. Source: https://musicdel.ir/
- «کام» — مهراب; 18 Azar 1405. Source: https://musicdel.ir/
- «مرسی که هستی» — گرشا رضایی; 18 Azar 1405. Source: https://musicdel.ir/
Rights: not approved. The site's footer says all content and template rights are reserved and copying without source attribution is prohibited; this is not a license granting public redistribution of the recordings. Rights page/policy: https://musicdel.ir/ (footer, rights notice).

### Rozmusic
Homepage lists new entries dated 18–19 Azar 1405, including:
- «ولی من» — شروین حاجی‌پور; 19 Azar 1405. Source: https://rozmusic.com/
- «مرسی که هستی» — گرشا رضایی; 18 Azar 1405. Source: https://rozmusic.com/
- «فراق» — کربلایی عباس نیکوکاران; 18 Azar 1405. Source: https://rozmusic.com/
- «دینجل» — سهند; 18 Azar 1405. Source: https://rozmusic.com/
- «هنوز اینجایی» — رینو; listed among current homepage tracks. Source: https://rozmusic.com/
Rights: not approved. The site's footer warns that all template/content rights are reserved and unauthorized copying may be legally pursued; no explicit license for public redistribution of these sound recordings was found. Rights notice: https://rozmusic.com/

### Musics-fa
Homepage shows entries dated 18–19 Azar 1405, including:
- «خداحافظی کردم از پیشت رفتم» — سمی لون; 19 Azar 1405. Source: https://musics-fa.com/
- «کاش میشد شب زیر بارون من به رویام میرسیدم» — هنرمند هوش مصنوعی (نام صاحب اثر مشخص نیست); 18 Azar 1405. Source: https://musics-fa.com/
- «بو قدر قشح اولما اولورم سنه» — افشین آذری; 18 Azar 1405. Source: https://musics-fa.com/
- «همین بود میگفتی دوسم داری منو» — عرشیاس; 18 Azar 1405. Source: https://musics-fa.com/
- «مرسی که هستی» — گرشا رضایی; 18 Azar 1405. Source: https://musics-fa.com/
Rights: not approved. The site's footer states all rights are reserved; the homepage's statement about supporting Iranian content owners through full-price payment does not grant third-party redistribution rights. Rights notice: https://musics-fa.com/

### Pop-music
Homepage shows new entries dated 18 Azar 1405, including:
- «مرسی که هستی» — گرشا رضایی; 18 Azar 1405. Source: https://pop-music.ir/
- «بارون و ببین» — الشن; 18 Azar 1405. Source: https://pop-music.ir/
- «بی هوا» — مهدی بی‌معین; 18 Azar 1405. Source: https://pop-music.ir/
- «هنوز اینجایی» — رینو; 18 Azar 1405. Source: https://pop-music.ir/
- «زیبای بی حد» — محمد علاالدین; 18 Azar 1405. Source: https://pop-music.ir/
Rights: not approved. The site's footer says all material and intellectual rights belong to Pop-music; no explicit public redistribution license for the recordings was located. Rights notice: https://pop-music.ir/

### Jenab-music
The inspected “new Iranian songs” collection contains a list of tracks such as «ایرون منه» — سهراب پاکزاد, «پاتوق» — پازل بند, «من ادامه میدمت» — رضا صادقی, and «زندگی ساده» — فرووال. However, the page itself is dated 1 June 2026 and does not provide a reliable publication date demonstrating that these entries were published after the 2026-12-08 baseline. The homepage's current visible page does not expose a dated new-track list.
- Collection page: https://www.jenab-music.com/دانلود-آهنگ-جدید-ایرانی/
Rights: not approved. The site's footer says material and intellectual rights are reserved; no explicit recording-level license authorizing public redistribution was found.

## Direct file URLs and duplicate checks
- No direct MP3 URL was collected for a track approved for redistribution. Download links visible on these sites are delivery links, not evidence of a redistribution license.
- Since no item passed the rights gate, no MP3 was fetched, no checksum was calculated, and no existing audio file was changed.

## Access and technical notes
- All five homepages were reachable through the web inspection used for this run.
- Exact publication dates were visible for the listed Musicdel, Rozmusic, Musics-fa, and Pop-music entries. Jenab-music's collection page did not provide a date after the baseline.
- Existing repository scripts/workflows were left untouched. In particular, the pre-existing `scraper.py` currently downloads from a much broader list of sites and does not implement the rights-evidence requirement; it was not run during this scan.

## Commit result
- Metadata-only report added; no audio files added.
- No existing files were removed or rewritten.
