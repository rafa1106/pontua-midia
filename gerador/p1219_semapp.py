# -*- coding: utf-8 -*-
"""Sáb 19/12 · Produto · Série "No automático" — objeção: "meu cliente não vai baixar app"."""
from render2 import *

BIZ = "Café da Praça"   # negócio fictício e genérico

LEGENDA = """“Meu cliente não vai baixar app nenhum.” 💬

E não precisa. O cartão dele fica no WhatsApp: ganhou ponto, falta pouco, recompensa liberada. Nada pra instalar, nada pra lembrar de abrir.

👉 Monte seu programa de fidelidade grátis: link na bio.

#fidelizacaodeclientes #programadefidelidade #pequenosnegocios #comerciolocal #cafeteria"""

S = [
cover("No automático · objeções",
      'Meu cliente não vai<br><span class="hl">baixar app nenhum.</span>',
      'E não precisa. O cartão dele fica no WhatsApp.',
      cta="Ver como →",
      notif_t="Recompensa liberada 🎉", notif_d=f"{BIZ} · aviso automático",
      phone_msgs=[("Oi, Marcos! ☕ Recompensa liberada: o próximo café é por nossa conta.", "08:40")],
      business=BIZ),

text("02", 'A objeção é certeira:<br><span class="hl">ele não vai instalar.</span>',
     'O celular dele já está cheio. Ninguém vai baixar um aplicativo pra ganhar café.<br><br>'
     'Por isso o pontua não pede isso. <b>Nenhum app do lado do cliente.</b>',
     eyebrow="A objeção"),

stat("03", "99%", C['amber'], "Por que o WhatsApp",
     'dos smartphones no Brasil têm WhatsApp instalado — e 88% dos usuários abrem todo dia.<br><br>'
     'O app que o seu cliente já tem é o que você precisa.',
     src="Fonte: Mobile Time/Opinion Box"),

listing("04", 'O que o cliente<br>faz de verdade',
     [("Dá o WhatsApp", "Uma vez, no balcão. Acabou o cadastro."),
      ("Recebe os avisos", "Ponto, falta pouco e recompensa liberada."),
      ("Volta e diz o número", "Sem cartãozinho, sem senha, sem app.")],
     eyebrow="No balcão"),

whatsapp("05", 'O cartão dele<br><span class="hl">mora aqui</span>.', BIZ,
     [("Oi, Marcos! ☕ Você ganhou 1 carimbo no café de hoje.", "08:40"),
      ("Faltam <b>2</b> pro seu café por nossa conta 💜", "08:40"),
      ("Boa, amanhã eu passo aí 😄", "08:52")],
     caption='Nada pra instalar.<br>Nada pra lembrar de abrir.', eyebrow="Exemplo"),

compare("06", 'Baixar um app<br>× receber no WhatsApp',
        "Com app",
        ["Instalar e criar senha", "Ocupa espaço no celular", "Ele nunca mais abre", "Aviso que ninguém vê"],
        "No pontua",
        ["Só o número dele", "Nada pra instalar", "Chega onde ele já está", "Aviso que ele lê"]),

cta("07", 'Sem app do lado<br><span class="hl">do seu cliente.</span>',
    'Monte seu programa de fidelidade em minutos e avise no WhatsApp de quem autorizou receber.',
    ps='Manda pra quem acha que fidelidade precisa de aplicativo.'),
]

if __name__ == "__main__":
    for p in build(S, "p1219_semapp"): print(p)
