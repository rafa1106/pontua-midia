# -*- coding: utf-8 -*-
"""Ter 15/12 · Ramo: pet shop · post único com a arte-base + notificação de WhatsApp sobreposta."""
import base64, io
from render2 import *
from render2 import _page

LEGENDA = """O dono some, mas o pet continua precisando de banho. 🐾

No pet shop, cliente fiel é rotina marcada. O pontua.club guarda o cartão de banhos no WhatsApp dele e avisa sozinho quando falta pouco pro próximo grátis.

👉 Monte o seu grátis: link na bio.

#petshop #banhoetosa #fidelizacaodeclientes #programadefidelidade #pequenosnegocios"""


def scene(path, notif_html):
    """Arte-base em tela cheia (1080x1350) + elementos HTML por cima."""
    im = image(str(ROOT / path)); buf = io.BytesIO(); im.save(buf, "JPEG", quality=95)
    uri = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    return _page(f'<div class="s" style="padding:0;background:#000"><img src="{uri}" style="position:absolute;inset:0;width:{W}px;height:{H}px">{notif_html}</div>')

S = [
scene("fontes/ramos/petshop.jpg",
      notif("", "Você ganhou 1 carimbo 🐾", "O banho grátis está mais perto",
            "left:58px;top:900px;width:480px;transform:rotate(-2deg)")),
]

if __name__ == "__main__":
    for p in build(S, "p1215_petshop"): print(p)
