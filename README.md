# Ghadeer Shaaban · Personal website

A responsive static website for research, engineering experience, news and selected certificates. The published pages require no Ruby, Jekyll or JavaScript framework.

## Preview locally

From this folder, run the following in PowerShell

```powershell
python -m http.server 4000 --bind 127.0.0.1
```

Open http://localhost:4000. Press Ctrl+C to stop the server.

## Edit the content

1. Edit `site-src/content.py` for the About text, publications, projects, experience, teaching, news, education and certificates.
2. Edit `site-src/build.py` for page structure and navigation.
3. Edit `assets/site/site.css` for colors and responsive styles. Gallery controls live in `assets/site/site.js`.
4. Regenerate the HTML with `python site-src/build.py`, then refresh the browser.

Python 3 is the only build requirement. The generated HTML is checked into the repository so GitHub Pages can serve it directly. Run the build again whenever you change the content or templates.

## Publish

Commit the edited source, regenerated HTML and any selected assets. In the repository’s GitHub Pages settings, use **Deploy from a branch**, select `master` and `/ (root)`. The `.nojekyll` file tells Pages to serve the static files directly.

## Public files

The root `.gitignore` allows only the website, selected assets and public build source. Keep private CVs, drafts and local files outside the repository. The `local/` directory is ignored and contains a local copy of the previous template. Git ignore rules do not remove files from earlier commits. Review the Git diff before publishing.

The Contact link opens LinkedIn. No email address is included in the website source or generated pages.
