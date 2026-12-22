# Champions Academy

Source and generated pages for the Champions Academy school website.

**Live site:** https://champions-bte.pages.dev/

## Build and preview

Requires Python 3. No packages or frontend build tools are needed.

```sh
python3 build.py
python3 -m http.server 8765 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:8765/.

## Project structure

- `build.py`: HTML templates, routes, redirects and sitemap generation.
- `content.py`: school content, programs, official registration link and image metadata.
- `static/`: styles, navigation/gallery behavior, headers and responsive school images.
- `dist/`: generated website, included for direct deployment.
- `media-library/`: additional Facebook photo candidates and source links; these are not published by the build.
- `HANDOVER.md`: editing and deployment guidance.
- `VERIFICATION.md`: original source audit and recorded verification.

## Current deployment

The existing Cloudflare Pages project is named `champions` and serves https://champions-bte.pages.dev/. It currently uses direct uploads. Creating this repository does not change hosting or automatically connect GitHub deployments.

After building, upload the **contents** of `dist/` (or a ZIP containing those contents at its root) as a production deployment in the existing Pages project. Preserve `_headers` and `_redirects`.

The default canonical origin is `https://champions.edu.ph`. To intentionally change it, build with `SITE_ORIGIN=https://your-domain.example python3 build.py`.

## Latest revisions

The current snapshot uses 12 reviewed, larger Facebook photographs throughout the homepage, programs, school-life gallery, About, Contact, and social previews. It includes responsive images, a manual hero slideshow, an accessible photo viewer, gallery filters, and reduced-motion support.

School branding and photographs remain the property of their respective owners. No open-source license is granted for those assets by this repository.

## Community photo library

The site uses 12 reviewed photographs from the school's Facebook page. Larger JPEG sources (940 pixels wide) are stored in `media-library/facebook-originals/`; source URLs and crop metadata are recorded in `photo-library.json`. The former 414-pixel thumbnails and four visually weak photographs have been removed. This is a curated collection, not a complete Facebook archive.

The image pipeline produces 480px, 768px, and 940px WebP variants at quality 91 without upscaling. It trims external white letterboxing only. The school crest remains the logo.

Build with `python build.py`. To re-prepare source photos, install Pillow and run `python prepare_media.py`. Run `python verify_site.py` (Pillow required) and `node --check static/navigation.js` before deployment. Verification rejects photo sources under 900px wide and any image file outside the approved library. All page photos, backgrounds, and social-sharing images use this library.

## Facebook photography refresh

The homepage hero and large supporting images now use original 2048 x 1365 photographs from the FILSCAP Campus Caravan shared by Champions Academy on December 4, 2026. Source links and credits are stored in media-library/facebook-refresh/sources.json and photo-library.json. Four full resolution event photographs and one additional school opening portrait expand the reviewed library from 12 to 17 photographs.

The large images have 480, 768, 1280, 1600 and 2048 pixel WebP variants. The small school opening portrait retains its original 940 pixel maximum. No source image is enlarged. The mobile hero explicitly requests a larger source for its tall cover crop. Rebuild the full photo library with python prepare_media.py, then python build.py and python verify_site.py.

## Motion reference

Motion follows the Luminous Dental Wellness site from the earlier project. One-time entrances travel 6–8px over 360ms. Internal page navigation uses a 140ms beige cover and a 260ms uncover, with normal anchor navigation, modified clicks and external links preserved. The hero photograph stays still until the visitor changes it. Photo changes wait for image decoding and use a directional 8px movement over 280ms. Gallery filters animate positions over 300ms. Buttons press at scale(.97). Reduced motion disables transitions. Headings use consistent normal typography, and buttons have simple rectangular edges.

## Shared albums and link previews

The shared Google Photos albums contain video. A 12-second silent film combines selected original 4K Family Day drone footage and 1080p FILSCAP footage. The website serves 1080p and 720p H.264 renditions with fast start. Its source manifest is in media-library/google-albums/video-sources.json. The film loads on playback, pauses off-screen and when the page is hidden, and honors reduced motion and data-saving preferences. The Family Day photograph is a native 3840px frame with responsive variants and provenance in photo-library.json.

The current deployment origin defaults to https://champions-bte.pages.dev. Change SITE_ORIGIN when deploying another domain. Social metadata uses the dedicated 1200x630 JPEG at /social/champions-academy-v2.jpg, with dimensions, type, alt text, an HTTPS absolute URL and a Twitter large-image card. Its HTML layout source is social-card.html. External messaging apps control their own preview caches.

## School-year photo folder

Nine selected originals from the supplied SY 2026–2027 Drive folder replace softer photographs across the homepage, school pages and academic pages. All nine originals have a shorter dimension of at least 3000px. The selection includes classroom participation, practical measuring, cooking, student work and a school gathering. Similar frames, soft images and individual ID-style portraits were left out. Source file references, original dimensions and filenames are recorded in media-library/drive-school/sources.json. Image variants range from 480px to 2560px and never enlarge the source. Published copies omit device metadata. Run prepare_media.py to reproduce the images.

## Additional term album

Five selected 4096x3072 originals from the second Google Photos album show classroom cultural dress, group participation and learning displays. The source manifest is media-library/term-album/sources.json. The homepage School Life section uses three accessible tabs with decoded image changes, keyboard navigation and 280ms directional movement. The school album includes a Celebrations filter. Grade School imagery now shows group participation and learning displays. The site retains its original enrollment application and the existing school film.

## Action photos and school-level correction

Four clear action photos were selected from the supplied 2022–2023 and 2024–2025 archives. Both Grade School images come from Activities SY2024-2025 / Grade 1 wise. Their source manifest includes the school level and evidence folder. They show a model volcano experiment in progress and pupils reacting to it. Mixed-age event images no longer represent Grade School. Grade 2 outdoor candidates were rejected because their faces were soft in motion. Two integrated-activity photos from 2022–2023 show collaborative work and are used as general school-life imagery without an inferred grade label. Published captions preserve the archive school year.
