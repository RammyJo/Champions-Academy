# Champions Academy website

The site is a dependency-free static build. Python renders standalone pages with native HTML navigation and a small enhancement script. The school’s existing Google Apps Script enrollment application handles the registration workflow.

## Run locally

From this directory, run:

```sh
python3 build.py
python3 -m http.server 8765 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:8765/. The local Python server serves pages and assets. Cloudflare Pages interprets the generated `_redirects` and `_headers` files.

## Routes

| Route | Purpose |
| --- | --- |
| `/` | School introduction, programs, formation, school life and admissions |
| `/about/` | Philosophy and institutional overview |
| `/history/` | The school’s origins and milestones |
| `/values/` | Official vision and mission and the two published values lists |
| `/faculty/` | Faculty overview and directory for approved profiles |
| `/program/` | Academic overview and program comparison |
| `/preschool/` | Nursery, Kindergarten and entry guidance |
| `/grade-school/` | Grades 1–6 |
| `/junior-high-school/` | Grades 7–10 |
| `/admissions/` | Four-step admissions journey |
| `/requirements/` | Published document checklist and conditional guidance |
| `/pre-register/` | Handoff to the existing Google Apps Script enrollment application |
| `/school-life/` | Campus and activity photos |
| `/news/` | Current updates and clearly dated archive links |
| `/contact/` | Office hours, phone numbers, email directory and directions |
| `/privacy/` | Public-site and registration privacy information for families |
| `/summer-class/` | Contact Admissions for current availability |
| Three original dated blog URLs | Short archive summaries |

The build emits permanent redirects for the previous Grade School URL, the Blog index, the Home alias and the unavailable nursery preview article. See `REDIRECTS` in `build.py`. Preserve these when migrating.

## Optional future Git integration

The live project currently uses direct upload; see README.md for its current deployment process. The following instructions describe creating a separate Git-integrated project, not changing the existing project.

1. Create a school-owned GitHub repository. Add the source from this folder. Remove the Sites-specific `.openai` directory for a Cloudflare-only repository.
2. In Cloudflare Workers & Pages, create a Pages project and import the repository. Choose the school’s production branch, the repository root, and no framework preset.
3. Set the build command to `python3 build.py` and output directory to `dist`. If the selected build image lacks Python, commit a freshly generated `dist` directory and use `exit 0` as the build command.
4. The default metadata origin is `https://champions.edu.ph`. Set `SITE_ORIGIN` to the agreed canonical origin when deploying under a different production hostname. Test the Pages preview before connecting any school domain.
5. Verify the enrollment link, response settings, image permissions, privacy notice, redirects, and access to the prior site backup before DNS cutover. Keep a rollback path to the previous deployment. Coordinate any legacy WordPress archive or redirect plan with the school's hosting administrator.

See [Cloudflare Pages static HTML deployment](https://developers.cloudflare.com/pages/framework-guides/deploy-anything/) and [Git integration](https://developers.cloudflare.com/pages/configuration/git-integration/).

If the school keeps WordPress, migrate the approved copy and optimized images into clean page and post templates on a remediated or fresh installation. Preserve the route map, Google Apps Script enrollment application handoff, and metadata. Recheck plugins and imported content before moving data.

## Update content

- **Programs and requirements.** Edit `PROGRAMS` and `REQUIREMENTS` in `content.py`. Confirm school-year details with Admissions first.
- **News.** Add entries to `ANNOUNCEMENTS` with an ISO date, title, and summary. The newest date appears first. Keep historical material in `ARCHIVE`.
- **Staff.** Add verified entries to `FACULTY` with group, name, role, and an optional portrait filename. Put approved portraits in `static/assets/`. Use square, optimized files and review current permission.
- **Photos.** Use approved school originals. Export responsive WebP variants at 480, 960 and 1440 pixels where the source allows. Update `PHOTOS` with accurate alternative text and aspect ratio. Retain asset provenance and photo permissions in school records.
- **Contact and forms.** Update the school constants in `content.py` and the public contact copy in `build.py` as needed. Confirm the target is the institution’s active form for the correct intake before publishing changes.

Run the build, inspect a preview, then commit the approved changes. Branding tokens live in `static/styles.css`.


## December 2026 redesign

Concept C uses locally served Newsreader and DM Sans, navy, blue, ivory and gold, a single lead photo, revised navigation, responsive layouts and a redesigned admissions journey. All 20 routes, 4 redirects and the custom 404 are preserved.

The original school app, configured as FORM in content.py, handles enrollment and student information. The public site stores only the selected academic level in session storage. It embeds the application and includes a standalone fallback. The school controls its internal styling, school year and processing.

Run python build.py, python verify_site.py and node --check static/navigation.js before deployment. Review desktop and mobile pages. The original app takes several seconds to load. Never submit test learner information into the production application.

The Cloudflare Pages project champions serves champions-bte.pages.dev. This release leaves champions.edu.ph and the enrollment application unchanged. The previous deployment ID is daafd2d5-31a6-44da-bd14-9bb3d9d21c4f. Its immutable URL is https://daafd2d5.champions-bte.pages.dev/.

## Latest presentation requirements

Keep content photos noninteractive: no image-opening links, no lightbox, no visible captions or source links. Keep alt text and repository source provenance. Do not remove photos to satisfy these requirements. The image helpers in build.py now emit plain images; moment_card uses school-photo, with categories retained for filtering. The carousel still rotates every 2500ms, with controls over the photograph.

Start Enrollment is the larger gold enroll-cta action. The invitation contains three real buttons with centered alignment. The compact footer should stay near half its earlier height, and its bottom corners must remain square so the page background does not show at the bottom edges.

Keep copy brief and easy to browse using short cards, program selectors, gallery filters and expandable details. Preserve the school's official vision and mission, conditional document guidance, staff grouping and the original enrollment application. Do not introduce fabricated school information. All source and generated dist changes must be committed and pushed to GitHub. The live Pages project still requires direct upload after the Git push; a push alone does not publish it.

Photo selection rule: compare original file contents across every published page, including assets with different names. The School Life browser uses cooking-group-2026, cooking-together, science-friends and mural-full, each once. Do not reintroduce volcano-laughter (identical to volcano-full) or first-grade-delight (cropped). Preserve complete frames; no image zoom or cover crop. Browser photographs are limited to 620px high and fit within their container.


Current-year album now has seven distinct photos, adding classroom-curiosity (November 2026), classroom-happiness-2026 and cooking-teacher-2026. Contact Admissions actions use one shared helper and button style across all pages. Photo depth belongs to the photo-frame/school-photo/portrait container, with no scaling or additional crop. Header hover underlines have a 16px inset.


Rejected photo: cooking-teacher-2026 is prohibited by user feedback about image quality. Both source manifests mark it rejected and photo() blocks publishing rejected records. Its replacement hands-on-discovery-2026 is an unused 4096 x 3072 original with the complete camera frame. Never select the rejected cooking portrait again.

The SY 2026–2027 album now contains nine photos. New gathering-joy-2026 and classroom-response-2026 are complete 4096 x 3072 originals, used once each.

Photo variety: user rejected showing multiple red-bandana classroom photos on the same page. classroom-response-2026 is removed from the current-year album; practical-skills-2026 replaces it with a different age group and a November outdoor measuring activity. Keep one red-bandana photo only and compare activity, clothing and setting as well as file identity when choosing additions. Album stays at nine images.
