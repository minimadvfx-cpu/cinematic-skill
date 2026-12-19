"""Instagram Reels (9:16) cut of the Hindi starter: the same voiceover and items, stacked in a column
so the camera can stay close on a tall frame. Render it with:

  render.py --project my-film --scene scene_reel.py --size 1080x1920 --out out/reel.mp4 --audio audio/mix.m4a

On a 9:16 frame zoom 1 shows 3840 x 6827 world units (4K wide, scaled to the frame width), so items
must be narrower than about 3400 to fit. Keep the bottom quarter clear for burned-in captions.
"""
from engine import BigText, Card, Counter, Film, PenMark, Route

ACCENT = (198, 92, 46)
INK = (34, 32, 30)
CARD_W, CARD_H, GAP = 3300, 1900, 3000          # four cards in a column, one per step
YS = [i * GAP for i in range(4)]
MID = (YS[0] + YS[-1]) / 2


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="studio")

    film.add(BigText("चेरी से कप तक", 0, -2600, 560, L(1) - 0.1, rgb=INK, shadow=False, grunge=False, type_on=0.7))
    film.add(PenMark("underline", 0, -2380, 3200, 50, t_in=W(1, "चेरी") - 0.2, dur=0.5, width=30, rgb=ACCENT))

    steps = [("उगना", ["झाड़ी पर, कॉफ़ी बेल्ट में"], 2),
             ("तोड़ना", ["सिर्फ़ पकी चेरियाँ", "फल धोकर या सुखाकर हटाया"], 3),
             ("भूनना", ["हरा बीज भूरा हो जाता है"], 4),
             ("बनाना", ["पीसा, उबाला, कप में डाला"], 5)]
    for (title, lines, line), y in zip(steps, YS):
        film.add(Card(0, y, CARD_W, CARD_H, L(line) + 0.05, title=title, lines=lines, accent=ACCENT, title_size=320, body_size=165))
    for a, b, line in zip(YS, YS[1:], (3, 4, 5)):
        film.add(Route((0, a + CARD_H / 2 + 60), (0, b - CARD_H / 2 - 60), t_in=L(line) - 0.2, dur=0.5, bend=-0.3, width=24, rgb=INK))
    film.add(Counter(1150, YS[2] + 1250, 420, 200, W(4, "दो") - 0.1, dur=1.0, suffix="°C", caption="भूनना", rgb=ACCENT))

    # camera: close on the title, then down the column (one card per line), then the whole journey
    film.shot(0.0, 0, -2500, 1.0)
    film.shot(E(1) + 0.3, 0, -1200, 0.75)
    for (title, lines, line), y in zip(steps, YS):
        film.shot(L(line) + 0.45, 0, y + 500, 0.98, rot=-0.4 if line % 2 else 0.4)
        film.shot(E(line) - 0.1, 0, y + 650 if line != 4 else y + 900, 0.92)
    film.shot(L(6) + 0.6, 0, 3500, 0.56)
    film.shot(film.duration, 0, 3400, 0.52, radius=20000, strength=0.1)
    return film
