"""Semana 07–11/12/2026: notícias (Dia da Justiça, Lei da Dosimetria, escala 5x2) + sistema. 11 stories + 4 feeds."""
import pathlib, sys
from playwright.sync_api import sync_playwright
import semana4 as S4

B, I, COR, ico, card, check, story, passo, fslide = S4.B, S4.I, S4.COR, S4.ico, S4.card, S4.check, S4.story, S4.passo, S4.fslide
NEWS = S4.NEWS
D = pathlib.Path(__file__).parent
OUT = D / "s5"; OUT.mkdir(exist_ok=True)
I["plug"] = '<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4"/>'
I["globe"] = '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>'
I["route"] = '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.5"/>'
I["folder"] = '<path d="M3 6.5A1.5 1.5 0 0 1 4.5 5H10l2 2.5h7.5A1.5 1.5 0 0 1 21 9v9.5a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 18.5z"/>'
I["mic"] = '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/>'
I["cert"] = '<rect x="3" y="4" width="18" height="12" rx="2"/><circle cx="12" cy="15.5" r="3"/><path d="M10.5 18l-1 3.5 2.5-1 2.5 1-1-3.5M7 8h10"/>'
ROXO, AZUL, VERDE, VERM, NAVY = "#6d28d9", "#1d4ed8", "#15803d", "#c2410c", "#0b2a6f"

def pill(t, cor=NAVY):
    return f'<span style="font:800 30px Inter;color:#fff;background:{cor};border-radius:999px;padding:14px 26px">{t}</span>'

ST = {}
# ---------------- SEGUNDA 07/12 ----------------
ST["2026-12-07_0900_story_noticia-dia-da-justica"] = story("Notícia · Expediente", "Dia da Justiça:<br><em>tribunais fechados.</em>",
    "Muitos tribunais não terão expediente hoje (7/12) e amanhã (8/12).", '<div class="cards" style="gap:16px">' +
    card("landmark", "azul", "STJ, Justiça Federal e Eleitoral", "E vários tribunais estaduais, como TJDFT, TJMS e TJGO.") +
    card("clock", "verde", "Prazo vencendo nesses dias?", "Prorroga para o 1º dia útil seguinte (CPC, art. 224, § 1º).") +
    card("alert", "verm", "Confira o seu tribunal", "Cada tribunal publica o próprio ato. Urgências vão para o plantão.") + '</div>' +
    NEWS("STJ, TJDFT, Justiça Federal e Justiça Eleitoral"), "Prazos organizados no LawNova")

ST["2026-12-07_1300_story_noticia-lei-dosimetria"] = story("Notícia · STF", "Lei da Dosimetria<br><em>em julgamento.</em>",
    "O STF analisa ações que questionam a Lei 15.402/2026.", '<div class="cards" style="gap:16px">' +
    card("doc", "azul", "O que a lei muda", "Critérios de cálculo e de cumprimento de penas (Código Penal e Lei de Execução Penal).") +
    card("gavel", "roxo", "Plenário virtual: 4 a 15/12", "Pedido de vista ou destaque pode adiar ou levar ao plenário físico.") +
    card("pause", "verm", "Aplicação suspensa", "O relator suspendeu sua aplicação às execuções penais no STF até o julgamento do mérito.") + '</div>' +
    NEWS("STF e Itatiaia"), "Notícias jurídicas toda semana aqui")

ST["2026-12-07_1800_story_resumos-ia-paginas"] = story("Resumos com IA", "300 páginas<br>de autos.<br><em>1 resumo.</em>", "",
    '<div style="display:flex;align-items:center;justify-content:center;gap:30px;margin-top:30px">'
    '<div style="position:relative;width:250px;height:300px">' + "".join(
        f'<div style="position:absolute;left:{i*16}px;top:{i*16}px;width:200px;height:250px;background:#fff;border:3px solid #c7d0e0;border-radius:18px"></div>' for i in range(4)) +
    '</div><svg width="90" height="90" viewBox="0 0 24 24" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
    '<div style="width:230px;height:280px;background:#0b2a6f;border-radius:22px;padding:34px 28px;display:flex;flex-direction:column;gap:16px">' + "".join(
        f'<div style="height:14px;border-radius:7px;background:{"#93c5fd" if i == 0 else "rgba(255,255,255,.55)"};width:{w}%"></div>' for i, w in enumerate([60, 95, 85, 92, 70, 88, 50])) + '</div></div>'
    '<div class="cards" style="gap:14px;margin-top:30px"><style>.card{padding:26px 34px}</style>' +
    card("spark", "roxo", "A IA lê os autos", "Você recebe o essencial e decide o próximo passo.") +
    card("folder", "azul", "Salvo no histórico", "Consulte de novo quando precisar.") + '</div>',
    "Resumos IA no LawNova")

# ---------------- TERÇA 08/12 ----------------
HOJE = [("08:30", "Prazo: manifestação", AZUL), ("10:00", "Audiência de instrução", VERM), ("14:00", "Reunião com cliente", ROXO),
        ("16:30", "Tarefa: revisar petição", VERDE)]
ST["2026-12-08_0900_story_calendario-dia"] = story("Calendário", "Abriu o sistema,<br><em>viu o seu dia.</em>",
    "Compromissos, audiências, reuniões, tarefas e prazos logo ao entrar:", '<div class="card" style="flex-direction:column;align-items:stretch;gap:14px;margin-top:40px;padding:34px">'
    '<div style="display:flex;justify-content:space-between;align-items:center"><span style="font:800 34px Poppins;color:#0b2a6f">Hoje</span>'
    '<span style="font:700 26px Inter;color:#6b7280">4 itens</span></div>' + "".join(
        f'<div style="display:flex;align-items:center;gap:20px;padding:20px;border-radius:20px;background:#f7f9fd;border-left:10px solid {c}">'
        f'<span style="font:800 30px Inter;color:#111827;width:100px">{h}</span><span style="font:600 31px Inter;color:#1f2937">{t}</span></div>' for h, t, c in HOJE) + '</div>'
    '<div style="margin-top:20px;font:500 26px Inter;color:#6b7280;text-align:center">Dados fictícios, apenas ilustrativos.</div>',
    "Calendário do LawNova")

ST["2026-12-08_1800_story_audiencias"] = story("Audiências", "Audiência marcada<br><em>não fica no papel.</em>", "", '<div class="cards">' +
    card("cal", "verm", "Na agenda do escritório", "Data e hora no Calendário, junto com prazos e tarefas.") +
    card("users", "azul", "A equipe sabe quem vai", "Responsável definido para cada audiência.") +
    card("bell", "verde", "Visão da semana", "Tudo o que vem pela frente, sem planilha paralela.") + '</div>',
    "Audiências organizadas no LawNova")

# ---------------- QUARTA 09/12 ----------------
COLS = [("A fazer", VERM, ["Contestação · Proc. 001", "Cálculo de liquidação"]), ("Fazendo", AZUL, ["Recurso inominado"]), ("Feito", VERDE, ["Petição inicial"])]
ST["2026-12-09_0900_story_tarefas-quadro"] = story("Tarefas", "Quem faz o quê<br><em>e até quando.</em>",
    "A antiga agenda virou Tarefas: entregas da equipe com responsável e prioridade.", '<div style="display:flex;flex-direction:column;gap:16px;margin-top:40px">' + "".join(
        f'<div class="card" style="flex-direction:column;align-items:stretch;gap:12px;padding:26px 30px"><div style="font:800 30px Poppins;color:{c}">{n}</div>' + "".join(
            f'<div style="display:flex;justify-content:space-between;align-items:center;background:#f7f9fd;border-radius:16px;padding:16px 20px;font:600 29px Inter;color:#1f2937">{t}<span style="width:46px;height:46px;border-radius:50%;background:{c};color:#fff;font:800 22px Inter;display:flex;align-items:center;justify-content:center">{"AB" if i % 2 == 0 else "CD"}</span></div>'
            for i, t in enumerate(ts)) + '</div>' for n, c, ts in COLS) + '</div>',
    "Tarefas com dono no LawNova")

ST["2026-12-09_1800_story_central-oab"] = story("Central Processual", "Seus processos<br><em>pela sua OAB.</em>", "", '<div class="cards">' +
    passo(1, "A OAB já vem cadastrada", "Você não precisa configurar nada para começar.") +
    passo(2, "As movimentações chegam", "Dos diários oficiais, direto para a sua tela.", "roxo") +
    passo(3, "A IA destaca o que importa", "Decisão em evidência, com sugestão de próximo passo.", "verde") + '</div>',
    "Teste o LawNova por 7 dias")

# ---------------- QUINTA 10/12 ----------------
ST["2026-12-10_0900_story_acompanhamento-processual"] = story("Processos", "Cada processo<br><em>com a sua história.</em>", "", '<div class="cards">' +
    card("folder", "azul", "Cadastro completo", "Partes, número e dados do processo num lugar só.") +
    card("route", "roxo", "Histórico e movimentações", "Tudo o que aconteceu, em ordem, sem procurar.") +
    card("user", "verde", "Responsáveis definidos", "A equipe sabe quem cuida de cada caso.") + '</div>',
    "Processos organizados no LawNova")

ST["2026-12-10_1800_story_financeiro-receber"] = story("Financeiro", "Quanto o escritório<br><em>tem a receber?</em>",
    "A resposta fica num painel, não numa planilha:", '<div class="cards">' +
    card("coins", "verde", "Recebimentos e cobranças", "Integrados ao Asaas.") +
    card("chart", "azul", "Previsto × realizado", "Veja o que entrou e o que ainda falta no mês.") + '</div>',
    "Financeiro do LawNova")

# ---------------- SEXTA 11/12 ----------------
ST["2026-12-11_0900_story_controladoria-responsavel"] = story("Controladoria", "Onde está<br><em>cada demanda?</em>",
    "Na controladoria, você vê em que etapa cada uma está:", '<div style="display:flex;flex-wrap:wrap;gap:14px;justify-content:center;margin-top:44px">' + "".join(
        pill(e, c) for e, c in zip(["Entrada", "Triagem", "Distribuição", "Execução", "Revisão"], [AZUL, ROXO, NAVY, VERDE, VERM])) + '</div>'
    '<div class="cards" style="margin-top:36px">' +
    card("user", "azul", "Com responsável", "Nada fica sem dono no meio do caminho.") +
    card("check", "verde", "Revisão antes de sair", "A última etapa confere o trabalho.") + '</div>',
    "Controladoria do LawNova")

ST["2026-12-11_1800_story_5x2-quarta"] = story("Escala 5x2", "Quarta (16/12)<br><em>a escala muda.</em>",
    "O escritório também é empregador. Antes de quarta:", '<div class="cards" style="gap:14px">' + "".join(check(t) for t in [
        "<b>Defina as 2 folgas</b> de cada pessoa da equipe", "<b>Confira a convenção</b> do sindicato da categoria",
        "<b>Redistribua tarefas</b> de quem estará de folga", "<b>Prazos com responsável</b> em todos os dias"]) + '</div>'
    '<div style="margin-top:20px;font:600 26px Inter;color:#6b7280">Fonte: EC 141/2026 (Planalto)</div>',
    "Organize a equipe em Tarefas")

# ---------------- FEEDS ----------------
CTA_BOX = lambda sub="Link na bio": f"""<div style="margin-top:56px;background:linear-gradient(90deg,#1d4ed8,#0b2a6f);border-radius:32px;padding:38px 44px;color:#fff">
 <div style="font:700 40px/1.25 Poppins">Teste o LawNova por 7 dias.</div><div style="font:500 28px Inter;margin-top:10px;opacity:.9">{sub}</div></div>"""

T = 5
EXT = {}
EXT[1] = fslide(1, T, f"""
<div style="margin-top:30px"><span class="tag">Acesso aos tribunais</span></div>
<div class="tt"><h1>Certificado,<br>senha, 2FA…<br><em>e o portal de novo.</em></h1></div>
<div class="lead">A extensão do LawNova ajuda no acesso aos portais dos tribunais.</div>
<div style="display:flex;gap:16px;margin-top:56px">{''.join(f'<div class="card" style="flex:1;flex-direction:column;gap:12px;padding:30px 20px;text-align:center">{ico(i, c, 90, 54)}<div class="h" style="font-size:32px;color:{COR[c][0]}">{t}</div></div>' for i, c, t in [("key","azul","Certificado A3"),("lock","roxo","Credenciais"),("badge","verde","2FA")])}</div>""")
EXT[2] = fslide(2, T, f"""
<div class="tt" style="margin-top:20px"><h2>O que é a<br><em>extensão LawNova.</em></h2></div>
<div class="lead">Um complemento para o navegador que você já usa.</div>
<div class="cards">
{card("globe","azul","Chrome, Edge e Firefox","Instala no navegador do escritório.")}
{card("portal","roxo","Identifica o portal","Reconhece o portal do tribunal que você abriu.")}
</div>""")
EXT[3] = fslide(3, T, f"""
<div class="tt" style="margin-top:20px"><h2>Como ela<br><em>ajuda no acesso.</em></h2></div>
<div class="cards">
{card("key","azul","Certificado A3","Apoio no acesso com o certificado digital físico.")}
{card("lock","roxo","Credenciais","Ajuda no login dos portais.")}
{card("badge","verde","Verificação em 2 etapas","Apoio no 2FA dos portais que exigem.")}
</div>""")
EXT[4] = fslide(4, T, f"""
<div class="tt" style="margin-top:20px"><h2>Ainda sem<br><em>certificado digital?</em></h2></div>
<div class="lead">A LawNova também emite e renova o seu.</div>
<div class="cards">
{card("cert","azul","A1 em nuvem e A3 físico","Os dois tipos para advogados.")}
{card("repeat","verde","Renovação","Mesmo que o certificado tenha sido emitido em outro lugar.")}
</div><div class="note">{ico("msg","azul",60,36)}WhatsApp comercial: (45) 9840-7446</div>""")
EXT[5] = fslide(5, T, f"""
<div class="tt" style="margin-top:40px"><h1 style="font-size:80px">Menos tempo<br>no login,<br><em>mais advocacia.</em></h1></div>
<div class="lead">Acesso aos tribunais, processos, prazos e tarefas no mesmo sistema.</div>{CTA_BOX()}""", seta=False)

PRZ = {1: fslide(1, 1, f"""
<div style="margin-top:20px"><span class="tag">Prazos</span></div>
<div class="tt"><h1>Vencimento que<br><em>não passa batido.</em></h1></div>
<div class="lead">No LawNova, os prazos têm uma tela só deles.</div>
<div class="cards" style="gap:16px"><style>.card{{padding:28px 34px}}</style>
{card("clock","verm","Tela de Prazos","Os vencimentos em ordem, do mais urgente ao mais distante.")}
{card("cal","azul","No Calendário","Prazos aparecem junto com audiências, reuniões e tarefas.")}
{card("user","verde","Com responsável","Cada prazo vira entrega de alguém da equipe.")}
</div>""", seta=False)}

IMP = {1: fslide(1, 1, f"""
<div style="margin-top:20px"><span class="tag">Implantação acompanhada</span></div>
<div class="tt"><h1>Você não recebe<br>só um login<br><em>e um manual.</em></h1></div>
<div class="cards" style="gap:14px"><style>.card{{padding:24px 32px}}.num{{flex:none;width:76px;height:76px;border-radius:22px;color:#fff;font:800 38px Poppins;display:flex;align-items:center;justify-content:center}}</style>
{passo(1,"Entendimento da rotina","Como o seu escritório trabalha hoje.")}
{passo(2,"Configuração do ambiente","O sistema do jeito da sua equipe.","roxo")}
{passo(3,"Treinamento da equipe","Todo mundo usando desde o começo.","verde")}
{passo(4,"Acompanhamento inicial","A gente acompanha o começo de perto.","verm")}
</div>""", seta=False)}

T = 6
X52 = {}
X52[1] = fslide(1, T, f"""
<div style="margin-top:30px"><span class="tag">EC 141/2026 · Escala 5x2</span></div>
<div class="tt"><h1>A escala muda<br>em <em>16/12.</em><br>E no escritório?</h1></div>
<div class="lead">O escritório de advocacia também é empregador. Veja o que muda para a sua equipe.</div>
<div style="display:flex;gap:22px;margin-top:50px">
 <div class="card" style="flex:1;flex-direction:column;gap:8px;padding:30px;text-align:center"><div style="font:800 96px Poppins;color:#1d4ed8">42h</div><div class="p">por semana a partir de 16/12/2026</div></div>
 <div class="card" style="flex:1;flex-direction:column;gap:8px;padding:30px;text-align:center"><div style="font:800 96px Poppins;color:#15803d">2</div><div class="p">dias de repouso semanal remunerado</div></div>
</div>""", src="Fonte: EC 141/2026 (Planalto)")
X52[2] = fslide(2, T, f"""
<div class="tt" style="margin-top:20px"><h2>O que diz<br><em>a emenda.</em></h2></div>
<div class="cards">
{card("clock","azul","42h, depois 40h","42h semanais a partir de 16/12/2026. Um ano depois, 40h, com até 8h por dia.")}
{card("cal","verde","2 dias de repouso","Remunerados, um deles preferencialmente aos domingos.")}
{card("coins","roxo","Salário mantido","A redução da jornada não pode diminuir o salário de quem já está contratado.")}
</div>""")
X52[3] = fslide(3, T, f"""
<div class="tt" style="margin-top:20px"><h2>Onde entra<br><em>a negociação.</em></h2></div>
<div class="cards">
{card("users","azul","Acordo ou convenção coletiva","Na transição de 1 ano, pode ampliar a jornada diária para distribuir as horas da semana.")}
{card("repeat","roxo","Compensação excepcional","Com, na média, 2 dias de repouso e pelo menos 1 por semana.")}
{card("alert","verm","Cláusulas antigas","As incompatíveis com a emenda perdem efeito em 16/12.")}
</div>""")
X52[4] = fslide(4, T, f"""
<div class="tt" style="margin-top:20px"><h2>Quem tem<br><em>regra própria.</em></h2></div>
<div class="cards">
{card("badge","azul","Diploma + remuneração alta","Com nível superior e remuneração de 2,5 vezes o teto do INSS ou mais.")}
{card("build","roxo","Pequenos negócios","Lei complementar pode prever transição para MEI, ME e EPP.")}
{card("landmark","verde","Servidores estatutários","Não são alterados diretamente pela emenda.")}
</div>""")
X52[5] = fslide(5, T, f"""
<div class="tt" style="margin-top:20px"><h2>Checklist do<br><em>escritório.</em></h2></div>
<div class="cards" style="gap:16px">
{check("<b>Liste a equipe</b> CLT: secretária, assistentes, auxiliares.")}
{check("<b>Defina as 2 folgas</b> de cada um e publique a nova escala.")}
{check("<b>Confira a convenção</b> do sindicato da categoria.")}
{check("<b>Redistribua prazos e tarefas</b> para quem estará no dia.")}
</div><div class="note">{ico("scale","azul",60,36)}Na dúvida, consulte um especialista trabalhista.</div>""")
X52[6] = fslide(6, T, f"""
<div class="tt" style="margin-top:40px"><h1 style="font-size:80px">Escala nova,<br><em>prazo nenhum<br>perdido.</em></h1></div>
<div class="lead">No LawNova, tarefas e prazos têm responsável e prioridade. Mudou quem está no escritório? Redistribua em minutos.</div>{CTA_BOX("Link na bio · salve e compartilhe")}""", seta=False)

FEEDS = {"2026-12-07_1000_carrossel_extensao-tribunais": EXT, "2026-12-08_1000_feed_tela-de-prazos": PRZ,
         "2026-12-09_1000_feed_implantacao-acompanhada": IMP, "2026-12-10_1000_carrossel_escala-5x2-escritorio": X52}

if __name__ == "__main__":
    so = sys.argv[1:]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for nome, html in ST.items():
            if so and not any(s in nome for s in so): continue
            f = D / f"_{nome}.html"; f.write_text(html, encoding="utf-8"); pg.goto(f.as_uri()); pg.wait_for_timeout(250)
            pg.screenshot(path=str(OUT / f"{nome}.png"))
            bot = pg.evaluate("Math.max(...[...document.querySelectorAll('.pg > *')].map(e=>e.getBoundingClientRect().bottom))")
            print(("ESTOURA " if bot > 1480 else "") + nome, round(bot))
        pg.set_viewport_size({"width": 1080, "height": 1350})
        for nome, sl in FEEDS.items():
            if so and not any(s in nome for s in so): continue
            for n, html in sl.items():
                f = D / f"_{nome}_{n}.html"; f.write_text(html, encoding="utf-8"); pg.goto(f.as_uri()); pg.wait_for_timeout(250)
                pg.screenshot(path=str(OUT / f"{nome}_{n}.png"))
                bot = pg.evaluate("Math.max(...[...document.querySelectorAll('.cards,.note,.lead,.card')].map(e=>e.getBoundingClientRect().bottom),0)")
                print(("ESTOURA " if bot > 1190 else "") + nome, n, round(bot))
        b.close()
