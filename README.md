# photo-bookmark-tag

把一张旅行照片变成「书签吊牌」打卡图：照片完整不裁剪，一角贴一张微倾的米白纸吊牌，黑字 + 金色标题、红色胶囊标签和定位图标。

Turn a travel photo into a "bookmark tag" check-in card. The photo is kept whole (no crop); a slightly tilted hanging paper tag is pasted in one corner with a gold title, red pill label and location pin.

## Usage

```bash
pip install -r requirements.txt
python3 bookmark_tag.py photo.jpg out.jpg examples/config.example.json
```

Config fields (all optional except as needed): `kicker`, `title1`, `title2`, `pill1`, `pill2`, `address1`, `address2`, `credit`, `footer`, `corner` (`br`/`bl`/`tr`/`tl`), `width` (output width, default 1500). Empty fields are skipped automatically.

## Fonts

Place these free OFL fonts in `fonts/` (from Google Fonts): Anton, Montserrat (variable), Cardo Italic. Chinese text uses Noto Sans CJK SC Bold by default; override with the `BOOKMARK_CJK_FONT` environment variable.

## License

MIT
