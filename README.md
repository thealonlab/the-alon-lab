# The Alon Lab website

Source for <https://thealonlab.org>. GitHub Pages builds it with
[Jekyll](https://jekyllrb.com/) automatically on every push to `main`.

## Where things live

| What | File |
|---|---|
| Navbar, footer, `<head>`, mobile menu (shared by every page) | `_layouts/default.html`, `_includes/nav.html`, `_includes/footer.html` |
| Menu items | `_data/navigation.yml` |
| Gallery photos | `_data/gallery.yml` (or `python3 add_gallery_image.py gallery/photo.jpg "Caption"`) |
| Styles shared by every page | `css/site.css` |
| Page content | `index.html`, `research.html`, `people.html`, … |
| Site name, author, excluded files | `_config.yml` |

## Editing a page

Each page starts with a short header ("front matter"):

```yaml
---
layout: default
title: "Research"          # browser tab title → "Research · The Alon Lab"
description: "..."         # search-engine description
nav: research              # which menu item is underlined
---
```

Optional markers inside a page:

- Anything above `<!-- END HEAD -->` (e.g. a page-specific `<style>`) goes into `<head>`.
- Anything below `<!-- PAGE SCRIPTS -->` goes at the end of `<body>`, after the footer.

Add `noindex: true` to the front matter to keep a page out of search engines.

## Adding a new page

Create `newpage.html` with the front matter above, then add it to
`_data/navigation.yml` if it should appear in the menu.

## Previewing locally (optional)

```sh
brew install ruby                   # once
export PATH="/opt/homebrew/opt/ruby/bin:$(ruby -e 'print Gem.user_dir')/bin:$PATH"
bundle install                      # once
bundle exec jekyll serve            # then open http://localhost:4000
```
