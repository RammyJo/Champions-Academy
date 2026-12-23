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

The attachment-specific photo revision removes clapping-2026 (attachment 1), community-2026 (2), outdoor-table-2026 (selfie 4), picnic-full (selfie 5), cooking-teacher-2026 (7), schoolyard-2026 (8) and tasting-2026 (9) from the pages. The Philippines group (3) appears once in the School Life gallery. Other country booth and exhibition photographs were removed from the active selection.

The Preschool image (6) uses a responsive layout crop showing the left 2840 pixels of the 4096-pixel source, with its full original height. This removes the far-right child's face, as requested. The image file is preserved. Junior High uses the requested solo portrait with glasses and books, once, with no gallery duplicate. Its source is from the supplied 2023–2024 collection and is an explicit selection for this page.

Every photograph appears once across the pages. The current-year homepage carousel contains four photographs and advances every 2500ms. It has previous, next, pause, swipe and keyboard controls. Rotation pauses off screen, on hover and focus, and in hidden tabs. Reduced motion and data saving start paused. Other images retain their full composition.

The layout and Luminous motion treatment are unchanged. Section entrances travel 6–8px over 360ms. Internal navigation uses a 140ms beige cover and a 260ms uncover. School Life tabs use an 8px directional move over 280ms.

The default deployment origin is https://champions-bte.pages.dev. Social metadata uses /social/champions-academy-v3.jpg.

## Staff directory

Edit FACULTY in content.py. The group keys are leadership, administration, teachers and security. The Principal profile uses the supplied Bernardilynn F. Warden card. Existing 615 × 990 staff cards display in full. Embedded names and roles are preserved, and accessible HTML equivalents remain available for assistive technology.

## Direct replacement pass and Principal portrait

Five photographs were replaced in their existing placements. Front-page exhibition-smile-2026 becomes puppet-projects-2026, and participation-2026 becomes culture-laughter-2026. About uses kitchen-laughter-2026 in place of the parent crowd. The archive replaces outdoor-full with project-full and flowers-full with friends-full. The replacement source manifest is media-library/replacement-selection/sources.json. No photo placement was removed in this pass.

The user-supplied Principal card is archived without modification in media-library/staff-provided. It is used only in the Principal profile. The profile uses the name printed on the card, Bernardilynn F. Warden. The historic timeline retains the familiar name Bambi Warden.

## Glass header and interaction refinement

The header background uses 80% opacity with backdrop blur. A responsive grid separates the brand, menu and enrollment action. Dropdown panels use their own readable surface, and the mobile menu scrolls inside the available viewport height. Actual header height sets scroll offsets. Fine-pointer hover states use small translations and color changes, without photo zoom. Buttons press at scale(0.97), meaning 97% of their normal size. Reduced motion removes the animated transitions. Content images and their clipping frames use 14px rounded corners.

Our Story uses friends-laughing, a 3024 × 4032 candid photograph of two older students laughing together over a notebook, from the supplied CA Activities album. It appears only on Our Story, with its full composition preserved. The two rejected Our Story photographs remain archived but are not referenced by the pages. Source details are in media-library/full-frames/sources.json. Bambi's portrait appears only in her Principal profile. The opening carousel starts with puppet-projects-2026, showing smiling pupils in uniform. The previous first photograph, culture-2026, remains second. The automatic interval remains 2500ms.

## Rounded surfaces and frosted navigation

Buttons, carousel controls, tabs, cards, menus, notices, form containers and colored sections use a coordinated rounded corner scale. The sticky header floats with an inset and a translucent surface, 28px backdrop blur, saturation, light edge and layered shadows. Fine-pointer hover feedback lifts controls 2-3px and slides tabs 4px; pressing retains scale(0.97). Reduced motion disables transitions, and reduced transparency or unsupported backdrop blur uses an opaque fallback. School photography is unchanged.

## Current photo and browsing presentation

Content photographs are plain, noninteractive images. The generated pages have no photo captions, source links, lightbox links or photo viewer. Alternative text remains for accessibility. Original source records remain in the repository for provenance, and no school photograph was removed or replaced in this release. The homepage carousel keeps its four images and 2500ms rotation; its controls sit over the image.

The footer uses a compact contact and navigation layout, rounded upper corners and square bottom corners. At 1440px it measures about 218px tall (previously 428px); at 390px, about 454px (previously 835px). Start Enrollment uses the enroll-cta class for a larger gold action. Admissions actions align on their vertical centers on wide screens and stack consistently on small screens.

Short program summaries, learning-area cards, document cards, history milestones and navigation cards replace longer reading blocks. Vision, mission and privacy details use native expandable sections. The official vision and mission, six document types, staff groups, contact details, route map and existing enrollment application are preserved.
