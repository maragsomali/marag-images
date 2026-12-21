> **Note (Dec 2026):** this static copy is no longer the plan. The owner chose to run the
> real site (repo `maragsomali/marag-editorial-hub`) on Firebase App Hosting; see
> `FIREBASE-DEPLOYMENT.md` there. Monthly issues are now written into the site's database
> by `website/tools/publish_issue_db.py` (workflow "Daabac cadadka"). The files below are
> kept for reference only and are no longer built or deployed.

# maragmagazine.so on Firebase Hosting

Static site generated from `website/content/` by `website/build.py` and deployed to Firebase Hosting by the GitHub Action **Website** (`.github/workflows/website.yml`).

## Layout
| Path | What |
|---|---|
| `website/content/issues/NN.json` | one file per issue (number, label, path, pdf, article order, optional cover/intro, `draft`) |
| `website/content/articles/*.json` | one file per article (path = original URL, title, category, summary, author, date, blocks, author bio) |
| `website/content/pages/*.json` | static pages such as `/ku-saabsan` |
| `website/static/` | files copied as-is: issue PDFs (`/api/public/media/pdf/issues/issue-N.pdf`, same URLs as the old site), covers, images |
| `website/assets/` | CSS, JS, self-hosted fonts, logo, social preview image |
| `cadadyo-cusub/` | where the monthly issue is dropped (see `cadadyo-cusub/README.md`) |
| `website/tools/import_issue.py` | turns a `cadadyo-cusub/cadadka-N/` folder into content |
| `website/tools/import_cache.py` | one-off: built the existing 20 issues from the site mirror in `cache/` |
| `website/tools/export_live.py`, `download_assets.py` | one-off: export of the old site's HTML, images and PDFs (workflow "Export live site") |
| `website/tools/preview.py` | local preview with Firebase-style clean URLs |

All old article URLs are kept (e.g. `/taxanaha-diin-iyo-dawlad-qaybtii-4-aad`, `/cadadyo/caddadka-20aad`, `/api/public/media/pdf/issues/issue-17.pdf`), so links already shared on Facebook, X and TikTok keep working.

## One-time setup (owner)
1. **Firebase project**: console.firebase.google.com → Add project (e.g. `marag-magazine`). Analytics optional.
2. **Hosting**: in the project, Build → Hosting → Get started (just click through; no CLI needed).
3. **Service account for GitHub**: Google Cloud console → IAM & Admin → Service Accounts → Create, role **Firebase Hosting Admin** (and **API Keys Viewer**, **Service Account User**) → Keys → Add key → JSON.
4. **GitHub** (repo `maragsomali/marag-images` → Settings → Secrets and variables → Actions):
   - Secret `FIREBASE_SERVICE_ACCOUNT` = the whole JSON key file contents. Never paste it in a chat.
   - Variable `FIREBASE_PROJECT_ID` = the project id (e.g. `marag-magazine`).
5. Run the **Website** workflow (Actions → Website → Run workflow). The site appears at `https://<project-id>.web.app`. Check it.
6. **Domain**: Firebase → Hosting → Add custom domain → `maragmagazine.so` (and `www`). Firebase shows DNS records (A / TXT); add them at the registrar of the .so domain. Only do this once the web.app version is approved, because this is the moment the old site stops being served.

## Monthly issue
Drop the folder in `cadadyo-cusub/cadadka-N/` (Word files, PDF, `cadad.txt`). Without `DIYAAR.txt` the issue is built as a draft and deployed to a 14-day preview channel (link in the workflow summary). Add `DIYAAR.txt` and it goes live.

## Not migrated (yet)
- Reader comments ("Faallooyinka") from the old site; the new site has no comment form.
- Old in-article images and exact formatting, until the export (`website/export/`) is processed.
