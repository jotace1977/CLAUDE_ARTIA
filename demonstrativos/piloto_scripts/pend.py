import json, datetime, os, sys
from collections import defaultdict
import openpyxl
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
BASE=os.path.dirname(os.path.abspath(__file__))
OUT=sys.argv[1]
USERS={312579:'Welder Figueiredo',312582:'Fabiana Carvalho',314222:'Talita Lima',312584:'Deocleciano Neto',285818:'Igor de Paula Quirino',303768:'André Ricardo Fabian'}
ST={1:'Aguardando aprovação',2:'Em análise',3:'Aprovado',4:'Reprovado',None:'Sem aprovação registrada'}
rows=[json.loads(l) for l in open(f'{BASE}/data/all.jsonl')]
names=json.load(open(f'{BASE}/data/names.json'))
norm=lambda x:' '.join((x or '').split())
acts={k:norm(v) for k,v in names['activities'].items()}
fold={k:[norm(p) for p in v['path']] for k,v in names['folders'].items()}
# nomes para itens não aprovados ainda não resolvidos
extra=json.load(open(f'{BASE}/data/names_pend.json')) if os.path.exists(f'{BASE}/data/names_pend.json') else {'activities':{},'folders':{}}
acts.update({k:norm(v) for k,v in extra['activities'].items()}); fold.update({k:[norm(p) for p in v['path']] for k,v in extra['folders'].items()})
pend=[r for r in rows if r['approvalStatus']!=3]
pend.sort(key=lambda r:(USERS.get(r['userId'],''),r['dateAt'],r['startTime'] or ''))
wb=openpyxl.Workbook()
thin=Side(style='thin'); B=Border(left=thin,right=thin,top=thin,bottom=thin)
H=PatternFill('solid',fgColor='FFC0C0C0'); T=PatternFill('solid',fgColor='FFFF9900')
fb=Font(name='Calibri',size=10,bold=True); f=Font(name='Calibri',size=10)
# Resumo
ws=wb.active; ws.title='Resumo'
ws['A1']='Horas lançadas e não aprovadas — Novembro/2026'; ws['A1'].font=Font(name='Calibri',size=14,bold=True)
ws['A2']='Estas horas NÃO constam nos demonstrativos de pagamento.'; ws['A2'].font=Font(name='Calibri',size=10,italic=True)
hd=['Consultor','Situação','Apontamentos','Horas']
for i,h in enumerate(hd,1):
    c=ws.cell(4,i,h); c.font=fb; c.fill=H; c.border=B; c.alignment=Alignment(horizontal='center')
agg=defaultdict(lambda:[0,0.0])
for r in pend: k=(USERS.get(r['userId'],str(r['userId'])),ST.get(r['approvalStatus'],str(r['approvalStatus']))); agg[k][0]+=1; agg[k][1]+=float(r['duration'])
rr=5
for (u,s),(n,h) in sorted(agg.items()):
    for i,v in enumerate([u,s,n,h],1):
        c=ws.cell(rr,i,v); c.font=f; c.border=B
    ws.cell(rr,4).number_format='0.0'; rr+=1
for i in range(1,5): ws.cell(rr,i).fill=T; ws.cell(rr,i).border=B; ws.cell(rr,i).font=fb
ws.cell(rr,1,'TOTAL'); ws.cell(rr,3,f'=SUM(C5:C{rr-1})'); ws.cell(rr,4,f'=SUM(D5:D{rr-1})').number_format='0.0'
for col,w in zip('ABCD',[30,28,14,10]): ws.column_dimensions[col].width=w
# Detalhe
wd=wb.create_sheet('Detalhe')
hd=['Consultor','Situação','Data','Início','Fim','Horas','Tipo de hora','Cliente','Projeto / Pasta','Atividade','Observação','Aprovador','Data da análise','Comentário do aprovador']
for i,h in enumerate(hd,1):
    c=wd.cell(1,i,h); c.font=fb; c.fill=H; c.border=B; c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
for j,r in enumerate(pend,2):
    p=fold.get(str(r['folderId']),[])
    v=[USERS.get(r['userId'],str(r['userId'])),ST.get(r['approvalStatus'],str(r['approvalStatus'])),datetime.date.fromisoformat(r['dateAt']),r['startTime'],r['endTime'],float(r['duration']),'Extra' if r['kindOfHours']=='extra' else 'Normal',p[0] if p else '',' / '.join(p[1:]),acts.get(str(r['activityId']),'Atividade sem nome'),norm(r['observation']),r.get('approverName') or '',datetime.date.fromisoformat(r['approvalDate']) if r.get('approvalDate') else None,r.get('approvalComments') or '']
    for i,x in enumerate(v,1):
        c=wd.cell(j,i,x); c.font=f; c.border=B; c.alignment=Alignment(vertical='top',wrap_text=i in (8,9,10,11,14))
    wd.cell(j,3).number_format='DD/MM/YYYY'; wd.cell(j,13).number_format='DD/MM/YYYY'; wd.cell(j,6).number_format='0.0'
for col,w in zip('ABCDEFGHIJKLMN',[22,22,11,7,7,7,10,16,40,34,60,16,12,30]): wd.column_dimensions[col].width=w
wd.freeze_panes='A2'; wd.auto_filter.ref=f'A1:N{len(pend)+1}'
fn=os.path.join(OUT,'Horas_Nao_Aprovadas_-_Novembro_2026.xlsx'); wb.save(fn)
missing={(r['activityId'],r['folderId']) for r in pend if str(r['activityId']) not in acts or str(r['folderId']) not in fold}
print(len(pend),'missing names',len(missing))
print(sorted({a for a,_ in missing}),sorted({b for _,b in missing}))
