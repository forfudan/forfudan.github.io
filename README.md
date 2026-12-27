# Personal website of Yuhao Zhu

The source of [zhuyuhao.com](https://zhuyuhao.com), built with [Hugo](https://gohugo.io) and the [Blowfish](https://blowfish.page) theme.

## Preview

```sh
brew install hugo opencc
scripts/make_hans.py
hugo server
```

## Writing

A post is one Markdown file, `content/posts/2026-12-27-a-title.md`. The date and the address come from the file name.

```markdown
---
lang: zh-Hant        # en, zh-Hans or zh-Hant
title: 標題
description: 副標題
tags: [Python]
---
```

Add `{{< katex >}}` to the text if it has formulas, written as `\( … \)` or `$$ … $$`.

The other pages exist in English and in traditional Chinese (`*.en.md` and `*.zh-hant.md`). The simplified Chinese files (`*.zh-hans.*`) are generated from the traditional ones by `scripts/make_hans.py` and are not kept in git. To keep some words in traditional characters, put `<!-- verbatim -->` before and after them.

| What | Where |
| --- | --- |
| Introduction on the homepage | `content/_index.*.md` |
| Work | `content/work/_index.*.md` |
| Papers | `data/papers.yaml` |
| CV | `content/cv/_index.*.md`, `static/doc/YUHAO_ZHU_CV.pdf` |
| Contact links | `config/_default/params.toml` |
| Styles | `assets/css/custom.css` |

## Theme

The theme is kept in `_vendor`, so a build downloads nothing. To update it, change the version and check the site before committing. `layouts/_default/single.html` and `layouts/partials/header/basic.html` replace files of the theme.

```sh
hugo mod get github.com/nunocoracao/blowfish/v3@v3.14.0
hugo mod vendor
```
