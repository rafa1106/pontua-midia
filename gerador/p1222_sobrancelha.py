# -*- coding: utf-8 -*-
"""Ter 22/12 · Ramo: sobrancelha e cílios · carrossel curto v2 (não há arte-base desse ramo em fontes/inventario.json)."""
from render2 import *

BIZ = "Studio Lumi"   # negócio fictício e genérico

LEGENDA = """Ela amou o design. Mas não remarcou. 👀

Em sobrancelha e cílios, a cliente volta no prazo ou não volta mais. No pontua.club cada atendimento vira carimbo e o aviso chega no WhatsApp dela — sem app, sem cartãozinho.

👉 Crie o seu grátis: link na bio.

#fidelizacaodeclientes #designdesobrancelha #extensaodecilios #pequenosnegocios #comerciolocal"""

S = [
cover("Para quem faz sobrancelha",
      'Ela amou o design.<br><span class="hl">Mas não remarcou.</span>',
      'Nesse ramo a cliente não some por preço. Some por passar do prazo.',
      cta="Arraste →",
      notif_t="Faltam 2 pro seu design grátis ✨", notif_d=f"{BIZ} · +1 carimbo",
      phone_msgs=[("Oi, Camila! ✨ Você ganhou 1 carimbo hoje. Faltam <b>2</b> pro seu design por nossa conta.", "16:30")],
      business=BIZ),

text("02", 'O prazo passa<br>e <span class="hl">a cliente esfria</span>.',
     'Ela saiu amando, tirou foto e disse “volto no mês que vem”.<br><br>'
     'Passaram seis semanas. Ela já foi em outra — e <b>ninguém falou com ela</b> nesse meio-tempo.',
     eyebrow="O que acontece"),

whatsapp("03", 'O lembrete sai<br><span class="hl">no WhatsApp dela</span>.', BIZ,
     [("Oi, Camila! ✨ Você ganhou 1 carimbo no design de hoje.", "16:30"),
      ("Faltam <b>2</b> carimbos pro seu design grátis 💜", "16:30"),
      ("Amei! Já quero marcar a próxima 😍", "16:47")],
     caption='Sem baixar app.<br>Sem cartãozinho pra perder.', eyebrow="Exemplo"),

listing("04", 'Recompensas que<br>funcionam nesse ramo',
     [("O 5º design é por nossa conta", "Serviço de entrada, de alta frequência."),
      ("Henna ou tintura de presente", "Um extra que ela já pediria — custo baixo."),
      ("Mimo no aniversário", "Chega no WhatsApp, sem ninguém precisar lembrar.")],
     eyebrow="Pra copiar"),

cta("05", 'Ela volta no prazo<br><span class="hl">porque foi lembrada</span>.',
    'Monte o programa de fidelidade do seu studio em minutos, com aviso no WhatsApp.<br>Grátis pra começar.',
    ps='Manda pra quem faz sobrancelha e cílios.'),
]

if __name__ == "__main__":
    for p in build(S, "p1222_sobrancelha"): print(p)
