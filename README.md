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

The default canonical origin is `https://champions-bte.pages.dev`. To intentionally change it, build with `SITE_ORIGIN=https://your-domain.example python3 build.py`.

## Latest revisions

The current snapshot uses 12 reviewed, larger Facebook photographs throughout the homepage, programs, school-life gallery, About, Contact, and social previews. It includes responsive images, a manual hero slideshow, an accessible photo viewer, gallery filters, and reduced-motion support.

School branding and photographs remain the property of their respective owners. No open-source license is granted for those assets by this repository.

## Community photo library

The site uses 12 reviewed photographs from the school's Facebook page. Larger JPEG sources (940 pixels wide) are stored in `media-library/facebook-originals/`; source URLs and crop metadata are recorded in `photo-library.json`. The former 414-pixel thumbnails and four visually weak photographs have been removed. This is a curated collection, not a complete Facebook archive.

The image pipeline produces 480px, 768px, and 940px WebP variants at quality 91 without upscaling. It trims external white letterboxing only. The school crest remains the logo.

Build with `python build.py`. To re-prepare source photos, install Pillow and run `python prepare_media.py`. Run `python verify_site.py` (Pillow required) and `node --check static/navigation.js` before deployment. Verification rejects photo sources under 900px wide and any image file outside the approved library. All page photos, backgrounds, and social-sharing images use this library.

## Photography and motion

The site uses 40 distinct school photographs, each once. Current school-year sources are in media-library/current-year/sources.json. Full-frame archive sources are in media-library/full-frames/sources.json. The opening carousel has six current-year scenes, including December student projects. The overview uses an original December 2026 outdoor class photograph. School Life starts with SY 2026–2027 and has a separate school archive section. Dates refer to the supplied album or dated original filename. Some archive photographs have no confirmed school year and retain a general archive label.

Selection favors different class groups, activities, and expressive moments. All images preserve the complete frame, with natural proportions and no image zoom. Small group photographs can include people who also appear incidentally in wider event scenes.

The front carousel advances every 2500ms. Next and previous buttons, horizontal swipe, a pause toggle, and keyboard arrows are supported. Rotation pauses off screen, while the page is hidden, on pointer hover, and when keyboard focus enters. Reduced motion and data saving start paused. The next image is decoded ahead of time. The stable frame contains each complete photograph.

Remaining motion follows the earlier Luminous reference. Section entrances travel 6–8px over 360ms. Internal navigation uses a 140ms beige cover and a 260ms uncover. School Life tabs use an 8px directional move over 280ms. Reduced motion disables these transitions.

The default deployment origin is https://champions-bte.pages.dev. Social metadata uses the 1200 by 630 JPEG at /social/champions-academy-v3.jpg. Its layout is in social-card.html.

## Staff directory

Edit FACULTY in content.py. The group keys are leadership, administration, teachers and security. The Principal's blank portrait is intentional. When the portrait is available, add a matching card to static/assets and set the portrait filename. Existing 615 × 990 staff cards display in full. Embedded names and roles are preserved, and accessible HTML equivalents remain available for assistive technology.
