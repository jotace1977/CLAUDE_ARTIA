#!/usr/bin/env python3
"""Gera o Kick Off v1 de um projeto a partir do modelo J2R (template_kickoff.pptx) e de um JSON de dados.

Uso: python3 gerar_kickoff.py template_kickoff.pptx dados.json saida.pptx

Qualquer texto que contenha "[A PREENCHER" sai em vermelho, para o GP identificar o que falta.
Veja kickoff/exemplo_PS_233.json para o formato do JSON.
"""
import copy, json, sys
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from lxml import etree

A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS = {"a": A}
PLACEHOLDER = "[A PREENCHER"
RED = "C00000"
NIVEL_COR = {"CRÍTICO": "C40000", "ALTO": "BF5000", "MÉDIO": "8B7000", "BAIXO": "2E7D32"}


def shape(slide, sid):
    for s in slide.shapes:
        if s.shape_id == sid:
            return s
    raise KeyError(f"shape {sid} não encontrado no slide")


def set_text(sh, lines):
    """Troca o texto mantendo a formatação do 1º parágrafo/1º run. Uma linha = um parágrafo."""
    if isinstance(lines, str):
        lines = lines.split("\n")
    body = sh.text_frame._txBody
    ps = body.findall(f"{{{A}}}p")
    p0 = ps[0]
    ppr = p0.find(f"{{{A}}}pPr")
    r0 = p0.find(f"{{{A}}}r")
    rpr = r0.find(f"{{{A}}}rPr") if r0 is not None else None
    if rpr is None:
        rpr = p0.find(f"{{{A}}}endParaRPr")
    for p in ps:
        body.remove(p)
    for line in lines:
        p = etree.SubElement(body, f"{{{A}}}p")
        if ppr is not None:
            p.append(copy.deepcopy(ppr))
        r = etree.SubElement(p, f"{{{A}}}r")
        nr = copy.deepcopy(rpr) if rpr is not None else etree.Element(f"{{{A}}}rPr")
        nr.tag = f"{{{A}}}rPr"
        if PLACEHOLDER in line:
            for f in nr.findall(f"{{{A}}}solidFill"):
                nr.remove(f)
            sf = etree.Element(f"{{{A}}}solidFill")
            etree.SubElement(sf, f"{{{A}}}srgbClr", val=RED)
            nr.insert(0, sf)
            nr.set("b", "1")
        r.append(nr)
        t = etree.SubElement(r, f"{{{A}}}t")
        t.text = line


def set_fill(sh, hexcolor):
    sppr = sh._element.spPr
    for f in sppr.findall(f"{{{A}}}solidFill"):
        f.find(f"{{{A}}}srgbClr").set("val", hexcolor)
    ln = sppr.find(f"{{{A}}}ln")
    if ln is not None:
        for f in ln.findall(f"{{{A}}}solidFill"):
            f.find(f"{{{A}}}srgbClr").set("val", hexcolor)


def remove_picture(slide, sh):
    rid = sh._element.xpath(".//a:blip/@r:embed")
    sh._element.getparent().remove(sh._element)
    for r in rid:
        if not slide.part._element.xpath(f'//*[@r:embed="{r}"]'):
            slide.part.drop_rel(r)


def add_box(slide, left, top, width, height, text, size=20):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = True
    run.font.color.rgb = RGBColor.from_string(RED)
    tb.line.color.rgb = RGBColor.from_string(RED)
    tb.line.dash_style = 4  # tracejado
    return tb


def exact(lst, n, what):
    if len(lst) != n:
        raise SystemExit(f"'{what}' precisa ter exatamente {n} itens (tem {len(lst)}). Use \"[A PREENCHER]\" nos que faltarem.")


def main(tpl, dados, out):
    d = json.load(open(dados, encoding="utf-8"))
    prs = Presentation(tpl)
    S = prs.slides

    # cabeçalho dos slides 2-10
    for i in range(1, 10):
        for s in S[i].shapes:
            if s.name == "TextBox 21" and s.has_text_frame:
                set_text(s, d["cabecalho"])

    # 1 - capa
    c = d["capa"]
    set_text(shape(S[0], 47), c["subtitulo"])
    set_text(shape(S[0], 48), c["tipo"])
    set_text(shape(S[0], 42), c["rodape"])
    logo = shape(S[0], 49)
    l, t, w, h = logo.left, logo.top, logo.width, logo.height
    remove_picture(S[0], logo)
    add_box(S[0], l, t, w, h, "[A PREENCHER: logo do cliente]", 18)

    # 2 - agenda
    set_text(shape(S[1], 18), d["agenda"]["escopo"])
    set_text(shape(S[1], 38), d["agenda"]["equipe"])

    # 3 - escopo
    e = d["escopo"]
    set_text(shape(S[2], 2), e["titulo"])
    exact(e["colunas"], 4, "escopo.colunas")
    cols = [(10, [12, 13, 14, 15]), (19, [21, 22, 23, 24]), (28, [30, 31, 32, 33]), (37, [39, 40, 41, 42])]
    for (tid, iids), col in zip(cols, e["colunas"]):
        set_text(shape(S[2], tid), col["titulo"])
        itens = list(col["itens"]) + [""] * (4 - len(col["itens"]))
        for iid, it in zip(iids, itens[:4]):
            set_text(shape(S[2], iid), ("• " + it) if it else "")

    # 4 - cronograma
    cr = d["cronograma"]
    set_text(shape(S[3], 2), cr["titulo"])
    pic = shape(S[3], 46)
    l, t, w = pic.left, pic.top, pic.width
    remove_picture(S[3], pic)
    fases = cr["fases"]
    cab = ["Fase / Marco", "Início", "Fim", "Responsável"]
    rows = len(fases) + 1
    rh = Emu(min(int(Emu(Pt(48))), int(5.4 * 914400 / rows)))
    tbl = S[3].shapes.add_table(rows, 4, l, t, w, rh * rows).table
    widths = [0.52, 0.14, 0.14, 0.20]
    for i, fr in enumerate(widths):
        tbl.columns[i].width = Emu(int(w * fr))
    for r in range(rows):
        vals = cab if r == 0 else [fases[r - 1].get(k, "") for k in ("fase", "inicio", "fim", "responsavel")]
        for ci, v in enumerate(vals):
            cell = tbl.cell(r, ci)
            cell.text = v
            run = cell.text_frame.paragraphs[0].runs[0] if cell.text_frame.paragraphs[0].runs else None
            if run is None:
                continue
            run.font.size = Pt(20)
            run.font.name = "Montserrat"
            if r == 0:
                run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor.from_string("003851")
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor.from_string("FFFFFF" if r % 2 else "EEF3F6")
                if PLACEHOLDER in v:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor.from_string(RED)
                else:
                    run.font.color.rgb = RGBColor.from_string("003851")
    set_text(shape(S[3], 47), cr["fonte"])

    # 5 - metodologia
    m = d["metodologia"]
    exact(m, 7, "metodologia")
    for (nid, did), f in zip([(10, 11), (18, 19), (26, 27), (34, 35), (42, 43), (50, 51), (58, 59)], m):
        set_text(shape(S[4], nid), f["nome"])
        set_text(shape(S[4], did), f["desc"])

    # 6 - premissas
    pr = d["premissas"]
    exact(pr, 6, "premissas")
    for (tid, did), cd in zip([(4, 9), (12, 13), (16, 17), (20, 21), (24, 25), (28, 29)], pr):
        set_text(shape(S[5], tid), cd["titulo"])
        set_text(shape(S[5], did), cd["desc"])

    # 7 - riscos
    rk = d["riscos"]
    exact(rk, 5, "riscos")
    for (rid, nid, fid, mid), x in zip([(12, 14, 13, 15), (17, 19, 18, 20), (22, 24, 23, 25), (27, 29, 28, 30), (32, 34, 33, 35)], rk):
        set_text(shape(S[6], rid), x["risco"])
        nivel = x["nivel"].upper()
        set_text(shape(S[6], nid), nivel)
        set_fill(shape(S[6], fid), NIVEL_COR.get(nivel, "8B7000"))
        set_text(shape(S[6], mid), x["mitigacao"])

    # 8 - equipe
    eq = d["equipe"]
    exact(eq["j2r"], 4, "equipe.j2r")
    exact(eq["cliente"], 5, "equipe.cliente")
    for (lid, vid), (lab, val) in zip([(10, 11), (12, 13), (14, 15), (16, 17)], eq["j2r"]):
        set_text(shape(S[7], lid), "• " + lab)
        set_text(shape(S[7], vid), val)
    set_text(shape(S[7], 25), eq["cliente_titulo"])
    for (lid, vid), (lab, val) in zip([(26, 27), (28, 29), (30, 31), (32, 33), (36, 37)], eq["cliente"]):
        set_text(shape(S[7], lid), "• " + lab)
        set_text(shape(S[7], vid), val)

    # 9 - governança (status, aceite, change, canais, riscos)
    g = d["governanca"]
    exact(g, 5, "governanca")
    for (tid, did), cd in zip([(4, 9), (20, 21), (16, 17), (28, 29), (24, 25)], g):
        set_text(shape(S[8], tid), cd["titulo"])
        set_text(shape(S[8], did), cd["desc"])

    # 10 - próximos passos
    pp = d["proximos_passos"]
    exact(pp, 4, "proximos_passos")
    for (tid, did), cd in zip([(4, 9), (12, 13), (16, 17), (28, 29)], pp):
        set_text(shape(S[9], tid), cd["titulo"])
        set_text(shape(S[9], did), cd["desc"])

    # 11/12 - contato do GP
    gp = d["gp"]
    set_text(shape(S[10], 10), [gp["email"], "www.j2rconsultoria.com.br", "contato@j2rconsultoria.com.br", gp.get("telefone", "(11) 4119-9850")])
    set_text(shape(S[11], 57), gp["nome"])
    set_text(shape(S[11], 58), gp["email"])
    set_text(shape(S[11], 59), gp.get("telefone", "(11) 4119-9850"))

    prs.save(out)
    print("gerado:", out)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
