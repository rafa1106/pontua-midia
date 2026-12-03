# -*- coding: utf-8 -*-
"""Qui 17/12 · Educação · O movimento de dezembro vai embora em janeiro."""
from render2 import *

BIZ = "Doceria Bela Flor"   # negócio fictício e genérico

LEGENDA = """O movimento de dezembro vai embora em janeiro. 🎄

Entra gente que nunca entrou na sua loja. Se ninguém fica com o contato, janeiro começa do zero outra vez. No carrossel, 3 coisas pra fazer agora pra esse cliente voltar — com o aviso chegando no WhatsApp, sem app pra ele baixar.

👉 Monte o seu clube: link na bio.

#fidelizacaodeclientes #pequenosnegocios #comerciolocal #programadefidelidade #doceria"""

S = [
cover("Educação",
      'Dezembro lota.<br><span class="hl">Janeiro, não.</span>',
      'Entra gente nova na loja toda hora.<br>Quase ninguém volta depois.',
      cta="Arraste →",
      notif_t="Faltam 2 pro seu doce grátis 🍰", notif_d=f"{BIZ} · +1 carimbo",
      phone_msgs=[("Oi, Marina! 🍰 Você ganhou 1 carimbo na compra de hoje.", "11:40")],
      business=BIZ),

text("02", 'Não é o mês<br><span class="hl">que muda.</span>',
     'É que ninguém ficou com um jeito de falar com quem entrou na loja em dezembro.<br><br>'
     'Quem comprou o presente de Natal compra uma vez, vai embora e <b>nunca mais ouve falar de você</b>.',
     eyebrow="O problema"),

compare("03", 'Dezembro sem clube<br>× dezembro com clube',
        "Sem clube",
        ["Vende e perde o contato", "Janeiro começa do zero",
         "Só volta quem lembrar", "O pico acaba e some"],
        "Com clube",
        ["Cadastra quem chega", "Janeiro começa com base",
         "O aviso lembra por você", "O pico vira cliente fiel"]),

listing("04", '3 coisas pra fazer<br>ainda em dezembro',
     [("Cadastre quem chega agora", "No balcão, em segundos, pelo WhatsApp. Sem app pro cliente baixar."),
      ("Carimbe a compra de presente", "Quem comprou pro outro também começa o cartão dele."),
      ("Deixe o aviso pronto pra janeiro", "O “falta pouco pro prêmio” chega quando a loja esfria.")],
     eyebrow="Na prática"),

stat("05", "99%", C['amber'], "Por que no WhatsApp",
     'dos smartphones no Brasil<br>têm <b>WhatsApp instalado</b>.<br><br>'
     'O cliente de dezembro já tem o canal. Falta você ter o contato dele.',
     src="Fonte: Mobile Time/Opinion Box"),

whatsapp("06", 'Em janeiro,<br><span class="hl">chega assim</span>.', BIZ,
     [("Oi, Marina! 🍰 Você tem 1 carimbo guardado aqui.", "10:05"),
      ("Faltam <b>2</b> pro seu doce grátis.", "10:05"),
      ("Nem lembrava! Passo aí sábado 😄", "10:21")],
     caption='O aviso sai sozinho e só para quem <b>autorizou</b> receber.', eyebrow="Exemplo"),

cta("07", 'O cliente de dezembro<br><span class="hl">pode ser o de janeiro.</span>',
    'Comece o cartão dele agora e deixe o WhatsApp lembrar quando a loja esfriar.',
    ps='Salva pra montar o seu antes do Natal.'),
]

if __name__ == "__main__":
    for p in build(S, "p1217_dezembro"): print(p)
