# -*- coding: utf-8 -*-
"""Qui 24/12 · Educação · Quanto tempo sem aparecer é "cliente sumido"."""
from render2 import *

BIZ = "Barbearia Nova Era"   # negócio fictício e genérico

LEGENDA = """Faz 40 dias que ele não aparece. Isso é normal? 🤔

Cada negócio tem seu ritmo de volta — e dá pra descobrir o seu em 3 passos. No carrossel, como achar esse prazo e o que fazer quando o cliente passa dele. Com o pontua.club, o convite de volta chega no WhatsApp de quem sumiu.

👉 Monte o seu grátis: link na bio.

#fidelizacaodeclientes #programadefidelidade #pequenosnegocios #comerciolocal #barbearia"""

S = [
cover("Educação",
      'Faz 40 dias.<br><span class="hl">Sumiu ou é normal?</span>',
      'Existe um número que responde isso<br>no seu negócio.',
      cta="Arraste →",
      notif_t="Faz tempo que você não aparece 💜", notif_d=f"{BIZ} · seu cartão está guardado",
      phone_msgs=[("Oi, Diego! 💜 Faz um tempo que você não passa aqui. Seu cartão tem <b>3 carimbos</b> guardados.", "09:30")],
      business=BIZ),

text("02", 'Cada negócio tem<br><span class="hl">seu próprio relógio</span>.',
     'Quem toma café na sua loja volta em poucos dias. Quem corta o cabelo volta semanas depois.<br><br>'
     'O <b>mesmo silêncio</b> quer dizer coisas diferentes em cada balcão.', eyebrow="O ponto"),

listing("03", 'Como achar<br>o seu número',
     [("Pense nos seus clientes de casa", "De quanto em quanto tempo eles costumam voltar?"),
      ("Anote esse intervalo normal", "Uma semana? Vinte dias? Um mês e meio? Esse é o ritmo da sua casa."),
      ("Dobre o intervalo", "Passou do dobro sem aparecer, não é coincidência: é cliente sumindo.")],
     eyebrow="Em 3 passos"),

text("04", 'Na prática,<br><span class="hl">fica assim</span>.',
     'Na barbearia do exemplo, o cliente de casa volta <b>a cada 25 dias</b>.<br><br>'
     'O dobro são <b>50 dias</b>. Quem passou disso entra na lista de quem merece um aviso — '
     'antes de virar cliente de outro lugar.', eyebrow="Exemplo (simulação)"),

compare("05", 'No achismo<br>× com o seu número',
        "No achismo",
        ["Não sabe quem some", "Lembra tarde demais",
         "Promoção pra geral", "Volta quem passa"],
        "Com o número",
        ["A lista sai sozinha", "Aviso na hora certa",
         "Só pra quem sumiu", "Volta com convite"]),

stat("06", "81%", C['amber'], "Por que no WhatsApp",
     'dos usuários de WhatsApp no Brasil<br>já <b>falam com empresas</b> por lá.<br><br>'
     'O convite de volta não precisa de app novo nem de ligação: chega onde ele já conversa.',
     src="Fonte: Mobile Time/Opinion Box"),

whatsapp("07", 'E o convite<br><span class="hl">chega assim</span>.', BIZ,
     [("Oi, Diego! 💜 Faz um tempo que você não passa aqui.", "09:30"),
      ("Seu cartão tem <b>3 carimbos</b> guardados. Faltam 2 pro corte grátis.", "09:30"),
      ("Nem lembrava disso. Sábado eu apareço 💪", "09:48")],
     caption='O aviso de cliente sumido sai no prazo que <b>você</b> definir — e só pra quem autorizou receber.', eyebrow="Exemplo"),

cta("08", 'Descubra o seu número.<br><span class="hl">O resto é automático.</span>',
    'Monte seu clube em minutos, defina o prazo de cliente sumido e deixe o convite sair no WhatsApp.',
    ps='Salva pra fazer a conta do seu negócio.'),
]

if __name__ == "__main__":
    for p in build(S, "p1224_prazosumido"): print(p)
