# Director Slop Stickers

**[Add to Telegram](https://t.me/addstickers/SlopFactoryInc)**

![All 16 stickers](preview.png)

| File | What it is |
| --- | --- |
| [png](png) | Stickers, 512 × 512, transparent |
| [icon-100.png](icon-100.png) | Pack icon |
| [emoji.txt](emoji.txt) | Which emoji goes with which sticker |
| [source](source) | Code that draws them |

## Change or add a sticker

Director Slop's parts (faces, arms, suit) are in [`source/slop.py`](source/slop.py). The stickers are the list `S` in [`source/build.py`](source/build.py): file name, emoji, caption, drawing. In a caption, `*` starts the pink text.

Edit the list, then rebuild. You need Python and Chrome or Edge.

```
pip install -r source/requirements.txt
python source/build.py "C:/Program Files/Google/Chrome/Application/chrome.exe"
```

This overwrites `png`, `preview.png`, `icon-100.png` and `emoji.txt`.

Then update the pack in [@Stickers](https://t.me/Stickers), from the Telegram account that owns it. Send each PNG as a file, without compression.

- `/addsticker` adds a new one
- `/replacesticker` swaps an old one
- `/delsticker` removes one

The caption font is Archivo Black, under the [Open Font License](source/OFL-archivo-black.txt).
