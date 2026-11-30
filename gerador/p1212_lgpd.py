# -*- coding: utf-8 -*-
"""Sáb 12/12 · Produto · Série "No automático" — objeção: "isso não vira spam?" (só quem autorizou)."""
from render2 import *

BIZ = "Café Dezoito"   # negócio fictício e genérico

LEGENDA = """“Isso não vai virar spam no WhatsApp do cliente?” 💬

Não. O aviso só vai para quem autorizou ao entrar no clube, e sai quando algo acontece com ele: ganhou ponto, falta pouco, recompensa liberada.

👉 Monte seu programa de fidelidade grátis: link na bio.

#fidelizacaodeclientes #programadefidelidade #pequenosnegocios #comerciolocal #atendimentoaocliente"""

S = [
cover("No automático · objeções",
      'Isso não vira<br><span class="hl">spam no WhatsApp?</span>',
      'Recebe quem autorizou. E só quando acontece algo com ele.',
      cta="Ver como →",
      notif_t="Recompensa liberada 🎉", notif_d=f"{BIZ} · aviso automático",
      phone_msgs=[("Oi, Marina! ☕ Recompensa liberada: o próximo café é por nossa conta.", "09:12")],
      business=BIZ),

text("02", 'O medo é justo:<br><span class="hl">ninguém quer ser chato.</span>',
     'Todo mundo já recebeu promoção de loja que nunca pediu. Esse não é o jogo aqui.<br><br>'
     'A diferença está em <b>quem recebe</b> e em <b>quando</b> a mensagem sai.',
     eyebrow="A objeção"),

listing("03", 'Como a autorização<br>acontece',
     [("O cliente entra no clube", "Ele dá o WhatsApp e aceita receber os avisos."),
      ("Ele sabe o que vem", "Ponto, falta pouco e recompensa do seu negócio."),
      ("Quem não quer, sai", "É só tirar do programa quando ele pedir.")],
     eyebrow="No balcão"),

stat("04", "81%", C['amber'], "Por que o WhatsApp",
     'dos brasileiros que usam WhatsApp já falam com empresas por lá.<br><br>'
     'Não é um canal novo para o seu cliente. É onde ele já responde.',
     src="Fonte: Mobile Time/Opinion Box"),

whatsapp("05", 'Aviso por evento,<br><span class="hl">não lista inteira.</span>', BIZ,
     [("Oi, Marina! ☕ Você ganhou 1 carimbo no café de hoje.", "09:12"),
      ("Faltam <b>2</b> pro seu café grátis 💜", "09:12"),
      ("Aeee, semana que vem eu fecho 😄", "09:30")],
     caption='Cada mensagem tem um motivo: algo mudou no cartão dele.', eyebrow="Exemplo"),

compare("06", 'Disparo em massa<br>× aviso por evento',
        "Disparo pra lista",
        ["Todo mundo recebe igual", "Sem motivo nenhum", "Cliente bloqueia", "Vira propaganda"],
        "No pontua",
        ["Só quem autorizou", "Quando o cartão anda", "Cliente espera o aviso", "Vira motivo de voltar"]),

cta("07", 'Mensagem com motivo<br><span class="hl">o cliente lê.</span>',
    'Monte seu programa de fidelidade em minutos e avise no WhatsApp de quem autorizou receber.',
    ps='Manda pra quem tem medo de encher o WhatsApp do cliente.'),
]

if __name__ == "__main__":
    for p in build(S, "p1212_lgpd"): print(p)
