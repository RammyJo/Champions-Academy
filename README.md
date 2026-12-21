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

## Current design revision

The latest design replaces the prior blue and gold presentation with an ivory and dark ink identity, a large typographic school masthead, unobscured photography, academic program rows, simple rules and restrained links. All shared page layouts and the mobile presentation use the same stylesheet, which was rebuilt from scratch. Homepage text and gallery captions are more factual. The original enrollment app, academic information, image source records, routes and redirects remain in place.

## School identity refinement

The current design retains the typographic masthead and clear editorial structure. It adds an ink blue purpose panel, the school crest beside its location, a quotation from the published school vision, larger academic previews, more considered image frames and a stronger footer. Muted brass details are limited to rules, small labels and directional arrows. Dropdown links, academic rows and enrollment actions have restrained hover and focus states, with reduced motion respected. The establishment year follows the existing school history entry for 2016.
