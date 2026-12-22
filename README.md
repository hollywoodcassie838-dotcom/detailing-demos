# Detailing demos

Ten standalone mobile auto detailing websites, a portfolio showcase, and a custom GitHub Pages `404.html`.

Each business page lives at `/<slug>/` and does not link to the showcase or to the other businesses. Shared CSS and JS use relative paths (`./assets/` from the root, `../assets/` from a business page). `404.html` is self-contained so it still renders when GitHub Pages serves it for a missing nested URL.

Facts on the pages come from the verified lead list: name, city, service area, phone, email, hours, services, ratings, and the one published price menu (Dirty Details). Real logos and work photos are bundled under `assets/businesses/<slug>/` only when they were fetched from that business's own public site or listing.

Open a local copy with:

```bash
python3 -m http.server
```

Regenerate the HTML after editing `build.py`:

```bash
python3 build.py
```
