# hentaigana

Typeset the 286 hentaigana (変体仮名) of Unicode by name, in LuaLaTeX and XeLaTeX.

Hentaigana are the old cursive kana found in Japanese letters, woodblock books and family registers. They are hard to type, and few fonts contain them. This package gives each one a short name and supplies the font.

    \usepackage{hentaigana}
    ...
    \hentaigana{ka-1}        the sign
    \hentaiganakanji{ka-1}   its parent kanji
    \hentaiganakana{ka-1}    the kana used today

See `hentaigana-doc.pdf` for all commands and a full chart.

## Files

- `hentaigana.sty`, `hentaigana-data.def`: the package
- `NotoSerifHentaigana-Regular.ttf`, `OFL.txt`: the font and its license
- `hentaigana-doc.tex`, `hentaigana-doc.pdf`: the documentation

## License

The package is subject to the LaTeX Project Public License 1.3c or later. The font Noto Serif Hentaigana, © 2023 The Noto Project Authors, is under the SIL Open Font License 1.1.

The package and its data were prepared with the help of AI.

Author: Koseki Megane, contact@kosekimegane.com
