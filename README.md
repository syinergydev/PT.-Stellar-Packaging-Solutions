# Stellar Packaging Solutions — Website Redesign (concept)

Static, bilingual (EN / ID) corporate website. No framework, no runtime dependencies.
Status: **concept for management review. Not deployed; the official site has not been touched.**

## Folders
| Path | Purpose |
|---|---|
| `public/` | Built site, ready to upload (clean URLs, sitemap, robots, `.htaccess`, `api/`) |
| `preview/` | Same site with `index.html` links: double-click `preview/index.html` to review offline (form needs the server below) |
| `content.py` | **All copy and data**, English and Indonesian side by side |
| `build.py` | Generator: `python build.py` rebuilds `public/` and `preview/` (needs Python 3 + Pillow) |
| `config.json` | Site URL, environment, SPS section mode, form endpoint |
| `src/site.css`, `src/site.js` | Styles and behaviour |
| `assets/` | Original images (+760px variants), self-hosted DM Sans, icons, OG image, `sps/` logos |
| `api/quote.php` | Production form handler (emails sales with artwork attached) |
| `server.py` | Local preview server with a working form endpoint (saves to `outbox/`) |

## URLs
`/` language chooser (x-default) · `/en/`, `/en/about/`, `/en/products/`, `/en/industries/`, `/en/production-quality/`, `/en/contact/`
· `/id/`, `/id/tentang-kami/`, `/id/produk/`, `/id/industri/`, `/id/produksi-kualitas/`, `/id/kontak/`.
Every page has canonical, hreflang (en, id, x-default), Open Graph, JSON-LD, and appears in `sitemap.xml`.

## Preview locally
```
python server.py            # http://localhost:8000  (serves public/)
python server.py preview 8080
```
Test enquiries are saved in `outbox/`. Nothing is emailed locally.

## Deploy (after management approval)
1. Set `site_url` in `config.json` to the real domain; use `"environment": "staging"` for a test domain (adds noindex and blocks robots).
2. `python build.py`, then upload `public/` to the host.
3. **Form:** on PHP hosting (cPanel) it works through `api/quote.php`; set `FROM_EMAIL` to a mailbox on your domain.
   On static-only hosting (Netlify, Vercel, GitHub Pages) set `form.endpoint` in `config.json` to a form service URL (e.g. Formspree) that returns JSON `{"ok":true}`, then rebuild.
   The page shows success **only** when the server answers `ok:true`; otherwise it shows the error plus WhatsApp / email fallbacks with the message prefilled.
4. Submit `sitemap.xml` in Search Console.

## SPS Corporate section
`config.json` → `sps_mode`:
- `"neutral"` (default): heading "Our corporate network" with neutral wording.
- `"confirmed"`: "Part of SPS Corporate" with the approved text. **Use only after Stellar confirms the affiliation.**
- `"off"`: section removed.

Logos in `assets/sps/` are **provisional crops** from the low-resolution reference image (not recreated or altered).
Replace each PNG (same file name) with the original high-resolution logo before launch. Names used for alt text are read from the image;
please verify them, especially `hica-asian-eatery`, `psa`, `kis`. Do not describe these companies as subsidiaries without confirmation.

## Content rules followed
Only figures from the original site are used (rotogravure, up to 9 colours, web up to 1,250 mm, 25–80 µm, ±0.1 mm, CPP/LLDPE/PET/BOPP, 25–50 µm CPP, 40–80 µm LLDPE).
No certifications, capacity, founding year or machinery specs were added. The two lamination photos are labelled as illustrations, not the Stellar plant.
Format icons on the Products page are illustrative line drawings.

## Data to request from Stellar (not on the original site)
Founding year, certifications, production capacity, MOQ, customer references, working hours, confirmation of the SPS affiliation, final logo files.

## Tested
12 pages × desktop / tablet / mobile: no console errors, no broken links or images, no horizontal overflow; form validation, success and failure paths, language switching.
`api/quote.php` could not be run in the build environment (no PHP): test one enquiry on the host.
