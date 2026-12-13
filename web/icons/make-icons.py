# Regenerates the home-screen and tab icons: python web/icons/make-icons.py
# Original pixel art (no game graphics): a cave with the kanji 洞 ("cave") set
# in the bundled DotGothic16 font (SIL OFL, see ../fonts/OFL.txt). Needs Pillow.
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONT = HERE.parent / "fonts" / "DotGothic16-subset.woff2"
GRID = 32  # art is drawn on a 32x32 grid, then scaled up with hard edges

SKY = (20, 22, 36)      # cave dark
ROCK = (74, 58, 92)     # purple rock
ROCK_LIT = (122, 98, 142)
GOLD = (255, 207, 107)  # --warm in index.html
SHADOW = (122, 62, 40)
CYAN = (127, 209, 255)  # --accent in index.html

# rows of rock hanging from the ceiling / rising from the floor, per column
CEIL = [7,7,6,5,4,4,6,4,3,3,3,4,3,2,2,2,3,2,2,3,5,3,3,3,4,4,5,7,5,5,6,7]
FLOOR = [7,6,5,5,4,3,3,3,2,2,3,2,2,2,2,2,2,3,2,2,2,3,3,2,3,3,4,4,5,5,6,7]


def art():
	im = Image.new("RGB", (GRID, GRID), SKY)
	d = ImageDraw.Draw(im)
	for x in range(GRID):
		d.line([(x, 0), (x, CEIL[x] - 1)], fill=ROCK)
		d.point((x, CEIL[x] - 1), fill=ROCK_LIT)
		d.line([(x, GRID - FLOOR[x]), (x, GRID - 1)], fill=ROCK)
		d.point((x, GRID - FLOOR[x]), fill=ROCK_LIT)

	# the kanji, 1-bit so it stays crisp
	glyph = Image.new("1", (20, 24))
	ImageDraw.Draw(glyph).text((0, 0), "洞", fill=1, font=ImageFont.truetype(str(FONT), 16))
	glyph = glyph.crop(glyph.getbbox())
	# embolden by a pixel: 1px strokes vanish at home-screen size
	bold = Image.new("1", (glyph.width + 1, glyph.height))
	bold.paste(1, (0, 0), glyph)
	bold.paste(1, (1, 0), glyph)
	glyph = bold
	x, y = (GRID - glyph.width) // 2, (GRID - glyph.height) // 2
	d.bitmap((x + 1, y + 1), glyph, fill=SHADOW)
	d.bitmap((x, y), glyph, fill=GOLD)

	# a small crystal on the floor
	for px, py in [(25, 25), (24, 26), (25, 26), (26, 26), (25, 27)]:
		d.point((px, py), fill=CYAN)
	d.point((25, 26), fill=(230, 250, 255))
	return im


def main():
	big = art().resize((GRID * 45, GRID * 45), Image.NEAREST)
	for name, size in [("icon-512.png", 512), ("icon-192.png", 192),
	                   ("apple-touch-icon.png", 180), ("favicon-32.png", 32)]:
		small = art() if size == GRID else big.resize((size, size), Image.LANCZOS)
		small.save(HERE / name, optimize=True)
		print(name, size)


if __name__ == "__main__":
	main()
