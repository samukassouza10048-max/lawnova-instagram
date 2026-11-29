"""Semana 30/11–04/12/2026: notícias jurídicas + sistema. 11 stories (1080x1920) + 4 feeds (1080x1350)."""
import pathlib, sys
from playwright.sync_api import sync_playwright
import semana3 as S3

B, I, COR, ico, card, check, story, passo, fslide = S3.B, S3.I, S3.COR, S3.ico, S3.card, S3.check, S3.story, S3.passo, S3.fslide
D = pathlib.Path(__file__).parent
OUT = D / "s4"; OUT.mkdir(exist_ok=True)
I["gavel"] = B.I["gavel"]
I["portal"] = '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4M7 9h6M7 12h10"/>'
I["news"] = '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 8h10M7 12h10M7 16h6"/>'
I["robot"] = '<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9.5 16h5"/>'
I["eye"] = '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'
I["lock"] = '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'
I["key"] = '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M15 8l2 2"/>'
I["sum"] = '<path d="M5 6h14M5 10h10M5 14h14M5 18h8"/>'

NEWS = lambda fonte: f'<style>.card{{padding:22px 32px}}</style><div style="margin-top:22px;font:600 26px Inter;color:#6b7280">Fonte: {fonte}</div>'

ST = {}
# ---------------- SEGUNDA ----------------
ST["2026-11-30_0900_story_noticia-stj-dupla-intimacao"] = story("Notícia · STJ", "Portal ou DJEN?<br><em>Vale o portal.</em>",
    "Na dupla intimação, o prazo conta pelo portal eletrônico.", '<div class="cards" style="gap:16px">' +
    card("gavel", "azul", "Tema 1.180 · repetitivo", "Corte Especial do STJ. A tese vale para todos os tribunais do país.") +
    card("portal", "verde", "Portal eletrônico prevalece", "Base: Lei 11.419/2006, art. 5º, que é lei específica.") +
    card("doc", "roxo", "Redação ajustada em 21/11", "As regras da Resolução CNJ 455/2022 continuam valendo.") + '</div>' +
    NEWS("STJ, via Conjur e Migalhas"), "Entenda no post de hoje, às 10h")

ST["2026-11-30_1800_story_central-todas-as-fontes"] = story("Central Processual", "Tribunais e diários<br><em>numa tela só.</em>",
    "A partir da sua OAB, as movimentações chegam sozinhas.", '<div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:44px;justify-content:center">' + "".join(
        f'<span style="font:800 32px Inter;color:#0b2a6f;background:#fff;border:2px solid #dfe6f3;border-radius:999px;padding:16px 28px;box-shadow:0 8px 20px rgba(11,42,111,.08)">{t}</span>'
        for t in ["TJSC", "TJPR", "TJSP", "TRT4", "TRT9", "TRF4", "STJ", "DJEN", "DJE"]) + '</div>'
    '<div style="display:flex;justify-content:center;margin:26px 0"><svg width="80" height="80" viewBox="0 0 24 24" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v16M5 13l7 7 7-7"/></svg></div>' +
    card("spark", "azul", "IA analisa cada movimentação", "Decisão ganha destaque e sugestão de próximo passo. Andamento fica no histórico."),
    "Teste o LawNova por 7 dias")

# ---------------- TERÇA ----------------
ST["2026-12-01_0900_story_noticia-stf-honorarios"] = story("Notícia · STF", "Honorários em acordos<br><em>com o poder público.</em>",
    "STF forma maioria pela inconstitucionalidade.", '<div class="cards" style="gap:16px">' +
    card("gavel", "azul", "ADI 5405 · ação da OAB", "Relator: ministro Dias Toffoli.") +
    card("coins", "verde", "9 votos pela inconstitucionalidade", "Contra regras de 5 leis federais que dispensavam honorários em acordos e parcelamentos.") +
    card("clock", "roxo", "Julgamento suspenso", "Em 19/11, aguardando os votos dos ministros ausentes.") + '</div>' +
    NEWS("STF e Jota"), "Acompanhe seus honorários no LawNova")

ST["2026-12-01_1800_story_resumos-ia"] = story("Resumos com IA", "Autos com 300<br>páginas? <em>Peça<br>o resumo.</em>", "", '<div class="cards" style="gap:16px">' +
    passo(1, "Escolha o processo", "Direto na tela de Resumos IA.") +
    passo(2, "Solicite à IA", "Ela lê os autos por você.", "roxo") +
    passo(3, "Leia quando ficar pronto", "O essencial, em minutos de leitura.", "verde") +
    passo(4, "Fica no histórico", "Consulte de novo sempre que precisar.", "verm") + '</div>',
    "Resumos IA no LawNova")

# ---------------- QUARTA ----------------
PIPE = ["Entrada", "Triagem", "Distribuição", "Execução", "Revisão"]
ST["2026-12-02_0900_story_controladoria-fluxo"] = story("Controladoria", "Demanda entrou?<br><em>Já tem caminho.</em>",
    "Cada etapa no seu lugar, com responsável e prazo:", '<div style="display:flex;flex-direction:column;gap:0;margin-top:40px;align-items:stretch">' + "".join(
        f'<div class="card" style="padding:20px 34px;gap:26px"><div class="num" style="background:{c}">{i + 1}</div><div class="h" style="margin:0;color:{c}">{e}</div></div>'
        + ('<div style="height:18px;width:6px;background:#c7d0e0;margin:0 0 0 76px;border-radius:3px"></div>' if i < 4 else '')
        for i, (e, c) in enumerate(zip(PIPE, ["#1d4ed8", "#6d28d9", "#0b2a6f", "#15803d", "#c2410c"]))) + '</div>',
    "Controladoria do LawNova")

SEM = ["SEG", "TER", "QUA", "QUI", "SEX"]
EVT = [("09:00", "Audiência de conciliação", "#c2410c"), ("11:00", "Reunião com cliente", "#6d28d9"), ("14:30", "Prazo: contestação", "#1d4ed8"),
       ("16:00", "Tarefa: protocolar recurso", "#15803d")]
ST["2026-12-02_1800_story_agenda-semana"] = story("Agenda", "Sua semana<br><em>logo ao entrar.</em>",
    "Audiências, reuniões, tarefas e prazos numa visão só:", '<div class="card" style="flex-direction:column;align-items:stretch;gap:16px;margin-top:40px;padding:34px">'
    '<div style="display:flex;gap:10px">' + "".join(
        f'<div style="flex:1;text-align:center;border-radius:18px;padding:14px 0;font:800 26px Inter;{"background:#0b2a6f;color:#fff" if d == "QUA" else "background:#eef2fa;color:#4b5563"}">{d}</div>' for d in SEM) + '</div>' + "".join(
        f'<div style="display:flex;align-items:center;gap:20px;padding:18px 20px;border-radius:20px;background:#f7f9fd;border-left:10px solid {c}">'
        f'<span style="font:800 30px Inter;color:#111827;width:110px">{h}</span><span style="font:600 31px Inter;color:#1f2937">{t}</span></div>' for h, t, c in EVT) + '</div>',
    "Agenda e audiências no LawNova")

# ---------------- QUINTA ----------------
ST["2026-12-03_0900_story_noticia-oab-ia"] = story("Notícia · OAB", "OAB cria regras<br><em>para empresas de IA.</em>",
    "Resolução 16/2026 do Conselho Federal, de 20/11.", '<div class="cards" style="gap:16px">' +
    card("doc", "azul", "Acordos com empresas de IA", "Termos de ajustamento de conduta para corrigir práticas que violem o Estatuto.") +
    card("users", "verde", "Supervisão humana", "Atividades privativas da advocacia preservadas, com o advogado no controle.") +
    card("lock", "roxo", "Sigilo e dados pessoais", "E publicidade que sugira que a IA substitui o advogado entra na mira.") + '</div>' +
    NEWS("Conselho Federal da OAB"), "No LawNova, a IA trabalha para você")

TAR = [("Total", "15"), ("Hoje", "2"), ("Atrasadas", "1"), ("Urgentes", "1")]
ST["2026-12-03_1800_story_tarefas-dono"] = story("Tarefas", "Cada prazo<br><em>com um dono.</em>",
    "Ninguém mais pergunta \"quem ficou de fazer isso?\"", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:40px">' + "".join(
        f'<div class="card" style="flex-direction:column;align-items:flex-start;gap:4px;padding:26px 30px"><div style="font:700 24px Inter;color:#6b7280;text-transform:uppercase;letter-spacing:.05em">{k}</div>'
        f'<div style="font:800 64px Poppins;color:{"#c2410c" if k in ("Atrasadas","Urgentes") else "#0b2a6f"}">{v}</div></div>' for k, v in TAR) + '</div>'
    '<div class="cards" style="gap:16px;margin-top:22px">' + card("user", "azul", "Responsável e prioridade", "A equipe sabe o que fazer primeiro.") + '</div>',
    "Tarefas com dono no LawNova")

# ---------------- SEXTA ----------------
ST["2026-12-04_0900_story_financeiro-honorarios"] = story("Financeiro", "Honorário recebido?<br><em>Confira num painel.</em>", "", '<div class="cards">' +
    card("chart", "azul", "Previsto × realizado", "O que entrou e o que ainda falta receber no mês.") +
    card("coins", "verde", "Cobranças integradas ao Asaas", "Recebimentos e cobranças junto com os processos.") +
    card("calok", "roxo", "Entradas e saídas", "O resultado do escritório sem planilha paralela.") + '</div>',
    "Financeiro sem planilha: LawNova")

ST["2026-12-04_1300_story_noticia-stf-delacao-advogado"] = story("Fique de olho · STF", "Advogado pode delatar<br><em>o próprio cliente?</em>",
    "O STF vai decidir no Tema 1441 (RE 1.490.568).", '<div class="cards" style="gap:16px">' +
    card("gavel", "azul", "Repercussão geral", "Reconhecida em dez/2025. Relator: ministro Luiz Fux. Mérito ainda sem data.") +
    card("lock", "verm", "Sigilo profissional", "A Lei 14.365/2022 proíbe o advogado de delatar cliente ou ex-cliente.") +
    card("users", "roxo", "OAB no caso", "O Conselho Federal atua como amicus curiae e defende a nulidade.") + '</div>' +
    NEWS("Conexão Tocantins / STF"), "Notícias jurídicas toda semana aqui")

ST["2026-12-04_1800_story_cta-semana"] = story("LawNova", "Feche a semana<br><em>com tudo em dia.</em>", "", '<div class="cards" style="gap:14px">' + "".join(check(t) for t in [
    "<b>Movimentações</b> chegam pela sua OAB", "<b>IA</b> separa decisão de andamento", "<b>Prazos</b> calculados em dias úteis",
    "<b>Tarefas</b>, agenda e financeiro juntos"]) + '</div>'
    '<div class="note" style="margin-top:24px">' + ico("key", "azul", 60, 36) + 'E também: certificado digital A1 e A3.</div>',
    "Teste o LawNova por 7 dias")

# ---------------- FEEDS ----------------
T = 6
DUP = {}
DUP[1] = fslide(1, T, f"""
<div style="margin-top:30px"><span class="tag">STJ · Tema 1.180</span></div>
<div class="tt"><h1>Portal ou DJEN?<br>O STJ definiu<br><em>qual intimação vale.</em></h1></div>
<div class="lead">Quando a mesma intimação chega pelo portal eletrônico e pelo diário, o prazo conta <b>pelo portal</b>.</div>
<div style="display:flex;gap:22px;margin-top:56px;align-items:center">
 <div class="card" style="flex:1;flex-direction:column;gap:10px;padding:34px;border:3px solid #15803d">{ico("portal","verde",96,58)}<div class="h" style="color:#15803d;font-size:46px">Portal</div><div class="p">vale para o prazo</div></div>
 <div style="font:800 60px Poppins;color:#9aa5b8">×</div>
 <div class="card" style="flex:1;flex-direction:column;gap:10px;padding:34px;opacity:.75">{ico("news","verm",96,58)}<div class="h" style="color:#c2410c;font-size:46px">DJEN</div><div class="p">não muda o início</div></div></div>""",
    src="Fontes: STJ (Corte Especial) · Conjur · Migalhas")
DUP[2] = fslide(2, T, f"""
<div class="tt" style="margin-top:20px"><h2>O que o STJ<br><em>decidiu.</em></h2></div>
<div class="cards">
{card("gavel","azul","Recurso repetitivo","Tema 1.180, Corte Especial. Os tribunais seguem a mesma tese.")}
{card("portal","verde","Prevalece o portal eletrônico","Termo inicial do prazo: a intimação do art. 5º da Lei 11.419/2006.")}
{card("doc","roxo","Ajuste de redação em 21/11","As diretrizes da Resolução CNJ 455/2022 continuam valendo.")}
</div>""")
DUP[3] = fslide(3, T, f"""
<div class="tt" style="margin-top:20px"><h2>Como funciona a<br><em>intimação pelo portal.</em></h2></div>
<div class="cards">
{card("eye","azul","Você consultou","A intimação conta do dia em que você abriu a comunicação no portal.")}
{card("clock","verm","Você não consultou","Após 10 dias corridos do envio, a intimação é considerada feita automaticamente.")}
</div><div class="note">{ico("scale","azul",60,36)}Lei 11.419/2006, art. 5º, §§ 1º e 3º.</div>""")
DUP[4] = fslide(4, T, f"""
<div class="tt" style="margin-top:20px"><h2>Na prática:<br><em>um exemplo.</em></h2></div>
<div class="cards" style="gap:18px">
{card("portal","azul","ter 01/12 · Enviada no portal","A intimação fica disponível para consulta.")}
{card("eye","verde","qui 03/12 · Você consultou","Esta é a data da intimação. O prazo começa no dia útil seguinte, sex 04/12.")}
{card("news","roxo","sex 04/12 · Saiu também no DJEN","Não altera o início do prazo, que já está correndo.")}
</div>""")
DUP[5] = fslide(5, T, f"""
<div class="tt" style="margin-top:20px"><h2>O que muda na<br><em>sua rotina.</em></h2></div>
<div class="cards" style="gap:16px">
{check("<b>Acompanhe o portal</b> de cada tribunal, e não só o diário.")}
{check("<b>Registre a data da consulta</b>: é ela que dispara o prazo.")}
{check("<b>Cuidado com os 10 dias</b>: sem consulta, a intimação acontece sozinha.")}
{check("<b>Quem litiga em massa</b> precisa de controle centralizado.")}
</div>""")
DUP[6] = fslide(6, T, """
<div class="tt" style="margin-top:40px"><h1 style="font-size:80px">Movimentação<br>nenhuma <em>escapa.</em></h1></div>
<div class="lead">No LawNova, as movimentações de tribunais e diários oficiais chegam pela sua OAB, numa tela só, e a IA já separa o que é decisão.</div>
<div style="margin-top:56px;background:linear-gradient(90deg,#1d4ed8,#0b2a6f);border-radius:32px;padding:38px 44px;color:#fff">
 <div style="font:700 40px/1.25 Poppins">Teste o LawNova por 7 dias.</div><div style="font:500 28px Inter;margin-top:10px;opacity:.9">Link na bio · salve e compartilhe</div></div>""", seta=False)

T = 8
DIA = {}
DIA[1] = fslide(1, T, f"""
<div style="margin-top:30px"><span class="tag">Por dentro do sistema</span></div>
<div class="tt"><h1>Um dia de<br>advocacia com o<br><em>LawNova.</em></h1></div>
<div class="lead">Das 8h às 18h: como o sistema trabalha junto com o escritório.</div>
<div style="display:flex;gap:14px;margin-top:60px">""" + "".join(
    f'<div style="flex:1;text-align:center;background:#0b2a6f;color:#fff;border-radius:24px;padding:20px 0;font:800 34px Poppins">{h}</div>' for h in ["8h", "9h", "11h", "14h", "16h", "18h"]) + "</div>")
def hora(n, h, titulo, texto, icone, cor, extra=""):
    return fslide(n, T, f"""
<div style="margin-top:30px;display:flex;align-items:center;gap:24px"><div style="background:#0b2a6f;color:#fff;border-radius:28px;padding:18px 34px;font:800 64px Poppins">{h}</div></div>
<div class="tt" style="margin-top:34px"><h2>{titulo}</h2></div>
<div class="lead">{texto}</div>
<div class="cards">{extra}</div>
<div style="position:absolute;right:40px;bottom:120px;opacity:.07">{ico(icone, cor, 420, 300)}</div>""")
DIA[2] = hora(2, "8h", "As movimentações<br><em>já chegaram.</em>", "Pela sua OAB, de tribunais e diários oficiais, sem abrir site nenhum.", "bell", "azul",
    card("badge", "azul", "Central Processual", "Tudo numa tela, pronto para a triagem.") + card("bell", "verde", "Sem configurar nada", "Sua OAB já é a chave de busca."))
DIA[3] = hora(3, "9h", "A IA separou<br><em>o que importa.</em>", "Decisão em destaque, com sugestão de próximo passo. Andamento no histórico.", "spark", "roxo",
    card("spark", "roxo", "Análise com IA", "Quando precisa, ela lê o processo inteiro.") + card("cal", "azul", "Prazo calculado", "Data final em dias úteis, pronta para virar tarefa."))
DIA[4] = hora(4, "11h", "Autos longos,<br><em>resumo pronto.</em>", "Escolha o processo, peça o resumo à IA e leia o essencial.", "sum", "verde",
    card("doc", "verde", "Resumos IA", "Tudo fica salvo no histórico.") + card("clock", "roxo", "Menos tempo lendo", "Mais tempo para a estratégia do caso."))
DIA[5] = hora(5, "14h", "Audiência<br><em>sem surpresa.</em>", "Agenda da semana com audiências, reuniões, tarefas e prazos numa visão só.", "cal", "verm",
    card("cal", "verm", "Agenda e Audiências", "Organizadas por data, logo ao entrar.") + card("users", "azul", "A equipe vê o mesmo", "Todo mundo sabe onde precisa estar."))
DIA[6] = hora(6, "16h", "Cada prazo<br><em>com um dono.</em>", "Tarefas com responsável e prioridade. A controladoria mostra cada demanda no seu lugar.", "users", "azul",
    card("users", "azul", "Tarefas e Controladoria", "Entrada, triagem, distribuição, execução e revisão.") + card("alert", "verm", "Atrasadas em destaque", "O que venceu aparece primeiro."))
DIA[7] = hora(7, "18h", "O mês<br><em>em números.</em>", "Recebimentos e cobranças integrados ao Asaas, com previsto × realizado.", "chart", "verde",
    card("coins", "verde", "Financeiro", "Sem planilha paralela.") + card("chart", "azul", "Previsto × realizado", "O que entrou e o que ainda falta receber."))
DIA[8] = fslide(8, T, """
<div class="tt" style="margin-top:40px"><h1 style="font-size:80px">Tudo isso<br><em>num lugar só.</em></h1></div>
<div class="lead">Central Processual, IA, prazos, agenda, tarefas, controladoria e financeiro, feitos para a rotina real da advocacia.</div>
<div style="margin-top:56px;background:linear-gradient(90deg,#1d4ed8,#0b2a6f);border-radius:32px;padding:38px 44px;color:#fff">
 <div style="font:700 40px/1.25 Poppins">Teste o LawNova por 7 dias.</div><div style="font:500 28px Inter;margin-top:10px;opacity:.9">Link na bio</div></div>""", seta=False)

ANT = lambda itens, cor, simb: "".join(
    f'<div style="display:flex;gap:16px;align-items:flex-start;font:500 30px/1.35 Inter;color:#1f2937;padding:14px 0;border-bottom:1.5px dashed #dfe6f3"><span style="color:{cor};font:800 34px Inter">{simb}</span>{t}</div>' for t in itens)
AD = {1: fslide(1, 1, f"""
<div style="margin-top:20px"><span class="tag">Antes × depois</span></div>
<div class="tt"><h1>Sua rotina<br><em>antes e depois.</em></h1></div>
<div style="display:flex;gap:22px;margin-top:44px">
 <div class="card" style="flex:1;flex-direction:column;align-items:stretch;gap:4px;padding:30px"><div class="h" style="color:#c2410c">Antes</div>{ANT(["Abrir site por site", "Contar prazo na mão", "Planilha de honorários", "Cobrar a equipe no WhatsApp"], "#c2410c", "✕")}</div>
 <div class="card" style="flex:1;flex-direction:column;align-items:stretch;gap:4px;padding:30px;border:3px solid #1d4ed8"><div class="h" style="color:#1d4ed8">Com o LawNova</div>{ANT(["Movimentações pela OAB", "Prazo calculado", "Financeiro com Asaas", "Tarefas com responsável"], "#15803d", "✓")}</div>
</div>""", seta=False)}

IA = {1: fslide(1, 1, f"""
<div style="margin-top:20px"><span class="tag">IA na advocacia</span></div>
<div class="tt"><h1>A IA trabalha<br><em>para você,</em><br>não no seu lugar.</h1></div>
<div class="lead">A IA faz o trabalho pesado. <b>A decisão é sempre do advogado.</b></div>
<div class="cards" style="gap:14px"><style>.card{{padding:26px 34px}}</style>
{card("spark","azul","Lê e analisa","Cada movimentação e, se preciso, o processo todo.")}
{card("check","verde","Sugere o próximo passo","Você avalia e decide o que fazer.")}
{card("doc","roxo","Resume autos longos","Para você ganhar tempo na leitura.")}
</div>""", seta=False)}

FEEDS = {"2026-11-30_1000_carrossel_stj-dupla-intimacao": DUP, "2026-12-01_1000_carrossel_um-dia-com-lawnova": DIA,
         "2026-12-02_1000_feed_antes-depois": AD, "2026-12-03_1000_feed_ia-para-voce": IA}

if __name__ == "__main__":
    so = sys.argv[1:]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for nome, html in ST.items():
            if so and not any(s in nome for s in so): continue
            f = D / f"_{nome}.html"; f.write_text(html, encoding="utf-8"); pg.goto(f.as_uri()); pg.wait_for_timeout(200)
            pg.screenshot(path=str(OUT / f"{nome}.png"))
            bot = pg.evaluate("Math.max(...[...document.querySelectorAll('.pg > *')].map(e=>e.getBoundingClientRect().bottom))")
            print(("ESTOURA " if bot > 1500 else "") + nome, round(bot))
        pg.set_viewport_size({"width": 1080, "height": 1350})
        for nome, sl in FEEDS.items():
            if so and not any(s in nome for s in so): continue
            for n, html in sl.items():
                f = D / f"_{nome}_{n}.html"; f.write_text(html, encoding="utf-8"); pg.goto(f.as_uri()); pg.wait_for_timeout(200)
                pg.screenshot(path=str(OUT / f"{nome}_{n}.png"))
                bot = pg.evaluate("Math.max(...[...document.querySelectorAll('.cards,.note,.lead,.card')].map(e=>e.getBoundingClientRect().bottom),0)")
                print(("ESTOURA " if bot > 1190 else "") + nome, n, round(bot))
        b.close()
