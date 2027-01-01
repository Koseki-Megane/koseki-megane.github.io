# Open data for reading old Japanese records

Old kana, eras, calendars, village names and family register terms, ready to drop into your project. Plain CSV files and RDF, free to reuse, no sign-up.

**Browse and download: https://koseki-megane.github.io**

日本の古い戸籍や古文書を読むための無料データです。変体仮名286字、元号248、701年から1872年までの旧暦、大正から今までになくなった市町村の名前、戸籍の用語が入っています。日本語の説明は https://kosekimegane.com/data にあります。

## What is inside

| File | Contents | Rows |
|---|---|---|
| `data/hentaigana.csv` | Every hentaigana in Unicode, with its parent kanji and sounds | 286 |
| `data/eras.csv` | Every Japanese era, with readings, start date and end date | 248 |
| `data/calendar.csv` | The old calendar from 701 to 1872: first day, leap month, month lengths | 1,172 |
| `data/years.csv` | Era years and Western years, from Tenpō to Reiwa | 210 |
| `data/former-municipalities.csv` | Towns and villages that have disappeared since 1920, and the municipality that holds the area today | 14,806 |
| `data/terms.csv` | Family register terms, with readings, meanings in Japanese and English, and Wikidata links | 38 |
| `data/characters.csv` | Old numerals, old kanji and the parent kanji of today's hiragana | 65 |
| `data/koseki.ttl` | Characters, terms and eras as linked data (SKOS) | |
| `anki/hentaigana-286.apkg` | Anki deck: learn the 286 hentaigana, font included | 286 |
| `anki/koseki-terms.apkg` | Anki deck: register terms and old kanji | 56 |
| `latex/hentaigana/` | LaTeX package: type any hentaigana by name, font included | 286 |

## Convert an old date in one line

```
$ python3 examples/japanese_date.py 天保 3 閏11 10
1832-12-31
```

Python 3, no dependency. It handles leap months, and the months of all lunisolar years from 701 to 1872.

Prefer a web page? The same data runs the [Japanese date converter](https://kosekimegane.com/en/japanese-date-converter), the [hentaigana chart](https://kosekimegane.com/en/hentaigana-chart) and the [Japanese village finder](https://kosekimegane.com/en/japanese-village-finder).

## Good to know

- Files are UTF-8 with a byte order mark, so they open correctly in Excel. In Python, read them with `encoding="utf-8-sig"`.
- Dates before 15 October 1582 are in the Julian calendar, later ones in the Gregorian.
- In `years.csv`, years before 1873 are marked `approximate`, because the last weeks of an old year can fall in the next Western year. `calendar.csv` gives the exact days.
- The month table matches [Andries Brouwer's](https://homepages.cwi.nl/~aeb/go/misc/jdate.html) for all 123 years from 1750 to 1872.
- AI was used to prepare the files. They have not been reviewed by an outside expert. Found a mistake? Please open an issue.

## Licenses

- Everything is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), credit "Koseki Megane", except:
- `data/calendar.csv`: [LGPL 2.1](https://www.gnu.org/licenses/old-licenses/lgpl-2.1.html), adapted from [Time4J](https://github.com/MenoData/Time4J).
- `data/former-municipalities.csv`: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), adapted from the [Geoshape municipality dataset](https://geoshape.ex.nii.ac.jp/city/) by CODH.
- `latex/hentaigana/`: LaTeX Project Public License 1.3c or later.
- The font in the hentaigana deck and in the LaTeX package, Noto Serif Hentaigana: SIL Open Font License, see `licenses/`.

To cite the first version: [doi.org/10.5281/zenodo.25839600](https://doi.org/10.5281/zenodo.25839600).

Made by [Koseki Megane](https://kosekimegane.com/en), which turns a photo of an old Japanese family register into plain language.
