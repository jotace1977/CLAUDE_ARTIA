import json, sys, os, copy, datetime
from collections import defaultdict
import openpyxl
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment

BASE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(BASE, 'tpl', 'template.xlsx')
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

USERS = {312579: 'Welder Figueiredo', 312582: 'Fabiana Carvalho', 314222: 'Talita Lima',
         312584: 'Deocleciano Neto', 285818: 'Igor de Paula Quirino', 303768: 'André Ricardo Fabian'}
EXCLUDE = {285818}  # consultor da própria Artia (treinamento), não é fornecedor J2R

rows = [json.loads(l) for l in open(os.path.join(BASE, 'data', 'all.jsonl'))]
names = json.load(open(os.path.join(BASE, 'data', 'names.json')))
norm = lambda x: ' '.join((x or '').split())
acts = {k: norm(v) for k, v in names['activities'].items()}
folders = {k: {'name': norm(v['name']), 'path': [norm(p) for p in v['path']]} for k, v in names['folders'].items()}

appr = [r for r in rows if r['approvalStatus'] == 3]
by_user = defaultdict(list)
for r in appr:
    by_user[r['userId']].append(r)

thin = Side(style='thin', color='FF000000')
B = Border(left=thin, right=thin, top=thin, bottom=thin)
HDR_FILL = PatternFill('solid', fgColor='FFC0C0C0')
TOT_FILL = PatternFill('solid', fgColor='FFFF9900')
NOFILL = PatternFill(fill_type=None)
f10 = Font(name='Calibri', size=10)
f10b = Font(name='Calibri', size=10, bold=True)
f12b = Font(name='Calibri', size=12, bold=True)

def client_project(fid):
    f = folders.get(str(fid))
    if not f:
        return '', ''
    p = f['path']
    client = p[0] if p else ''
    proj = ' / '.join(p[1:]) if len(p) > 1 else ''
    return client, proj

summary = []
for uid, items in sorted(by_user.items(), key=lambda kv: USERS.get(kv[0], '')):
    if uid in EXCLUDE:
        continue
    items.sort(key=lambda r: (r['dateAt'], r['startTime'] or '', int(r['id'])))
    wb = openpyxl.load_workbook(TPL)
    ws = wb.active
    nome = USERS[uid]
    ws.title = nome.split()[0].upper()[:31]
    ws['C4'] = nome
    ws['C5'] = None          # cargo: a preencher
    ws['J4'] = None          # área: a preencher
    ws['C6'] = '01/11/2026 a 30/11/2026'
    ws['C8'] = None          # valor fixo: a preencher
    ws['C9'] = None          # valor hora: a preencher
    for a in ('K14', 'K15', 'K16', 'K17'):
        ws[a] = None         # dados bancários: a preencher

    # limpa a área abaixo da tabela de comissões
    for r in range(26, 36):
        for c in range(2, 13):
            cell = ws.cell(r, c)
            cell.value = None
            cell.fill = NOFILL
            cell.border = Border()

    start = 27
    ws.cell(start, 2, 'APONTAMENTOS DE HORAS APROVADOS — NOVEMBRO/2026').font = f12b
    ws.cell(start, 2).alignment = Alignment(horizontal='left', vertical='center')
    hdr = start + 1
    heads = {2: 'CLIENTE / PROJETO', 3: 'ATIVIDADE', 4: 'DATA', 5: 'HORÁRIO', 6: 'HORAS', 7: 'OBSERVAÇÃO'}
    for c in range(2, 12):
        cell = ws.cell(hdr, c)
        cell.value = heads.get(c)
        cell.fill = HDR_FILL; cell.border = B; cell.font = f10b
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    ws.merge_cells(start_row=hdr, start_column=7, end_row=hdr, end_column=11)
    ws.row_dimensions[hdr].height = 20

    r0 = hdr + 1
    for i, e in enumerate(items):
        r = r0 + i
        client, proj = client_project(e['folderId'])
        cp = client + (' — ' + proj if proj else '')
        act = acts.get(str(e['activityId']), 'Atividade sem nome')
        d = datetime.date.fromisoformat(e['dateAt'])
        hor = f"{e['startTime'] or ''}–{e['endTime'] or ''}" if e['startTime'] else ''
        kind = '' if e['kindOfHours'] in (None, 'normal') else ' (extra)'
        vals = {2: cp, 3: act, 4: d, 5: hor, 6: float(e['duration']), 7: (e['observation'] or '').strip() + kind}
        for c in range(2, 12):
            cell = ws.cell(r, c)
            cell.value = vals.get(c)
            cell.border = B; cell.font = f10; cell.fill = NOFILL
            cell.alignment = Alignment(vertical='top', wrap_text=True,
                                       horizontal='center' if c in (4, 5, 6) else 'left')
        ws.cell(r, 4).number_format = 'DD/MM'
        ws.cell(r, 6).number_format = '0.0'
        ws.merge_cells(start_row=r, start_column=7, end_row=r, end_column=11)
        # altura aproximada pela maior coluna de texto
        lines = max(len(cp) / 45, len(act) / 33, len(vals[7]) / 105, 1)
        ws.row_dimensions[r].height = 13.5 * int(lines + 0.999) + 2
    last = r0 + len(items) - 1
    tr = last + 1
    for c in range(2, 12):
        cell = ws.cell(tr, c)
        cell.fill = TOT_FILL; cell.border = B; cell.font = f10b
    ws.cell(tr, 2, 'TOTAL DE HORAS APROVADAS')
    ws.merge_cells(start_row=tr, start_column=2, end_row=tr, end_column=5)
    ws.cell(tr, 6, f'=SUM(F{r0}:F{last})').number_format = '0.0'
    ws.cell(tr, 6).alignment = Alignment(horizontal='center')
    ws.merge_cells(start_row=tr, start_column=7, end_row=tr, end_column=11)
    ws.row_dimensions[tr].height = 20

    ws['C10'] = f'=F{tr}'
    ws['C10'].number_format = '0.0'
    ws.print_area = f'A1:L{tr + 1}'
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.print_title_rows = f'{hdr}:{hdr}'

    fn = f"Demonstrativo_Pagamento_Fornecedor_-_{nome.replace(' ', '_')}_-_Novembro_2026.xlsx"
    wb.save(os.path.join(OUT, fn))
    summary.append((nome, len(items), sum(float(e['duration']) for e in items), fn))

for s in summary:
    print(s)
