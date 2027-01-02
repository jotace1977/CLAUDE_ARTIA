# Rotina Suporte → Artia (PRODUÇÃO desde 02/12/2026)

Especificação operacional e estado da rotina que lê a caixa `suporte@j2rconsultoria.com.br`,
cria/atualiza atividades no Artia, controla saldo de horas (CF/CT/ABAP/GS) e espelha apontamentos.

**Agendamento:** de hora em hora, em dias úteis (seg–sex, fuso America/Sao_Paulo), via tarefa agendada
do Claude Code. Cada execução lê este arquivo, processa os e-mails recebidos **após o "último e-mail
processado"** registrado no fim do histórico, aplica as Etapas 1–3, atualiza o histórico e faz commit/push
no branch `claude/upbeat-hawking-jcxlpp`.

## Referências no Artia (organização J2R Consultoria 165411)

| Item | ID |
|---|---|
| Grupo de trabalho "02. Suporte em Andamento" | 6681502 |
| Pasta de triagem "01. Chamados Recebidos (Triagem)" | 6760487 |
| Responsável padrão: Flávia Rossi (user) | 310191 |
| Campo personalizado "Solicitante" (hash) | d1ae7b3d993d3a867e01089edb5c98b0bf398993 |
| Campo personalizado "Processo triagem?" (hash; opções Sim/Não) | 0978b7d306d05195730b959ec9e5b2e26f9eb1b0 |

Tipos de atividade (folder_type): CF = 718290 · CT = 718289 · ABAP = 718291 · GS = 718292

Equipes (Etapa 3): Consultor Funcional 16064 (Gabriela Lino, Lucimara) · Gerente Suporte 16065 (Flávia Rossi) · ABAP 16066 (Deocleciano Neto) ·
Consultor Técnico 16067 (Marcelo Garcia) — composição de 08/12; Welder Figueiredo (312579) sem equipe. Consultar a composição atual a cada execução.

## Mapeamento domínio → cliente → contrato

**Domínios de parceiros/terceiros definidos pelo usuário em 16/12/2026** (o e-mail desses domínios conta como e-mail
do cliente na Etapa 1):

| Domínio | Cliente |
|---|---|
| @epiuse.com.br | CEREAL |
| @numenit.com | Logicalis |
| @weservice.pro | Logicalis |
| @fiap.com.br | ALURA |
| @hiranoassessoria.com.br | ALURA |
| @ctrens.com.br | CAF |
| @despegar.com | DECOLAR |
| @primeitbr.com.br | ENVU |
| @br.ey.com | EY (Ernst & Young) |
| @ngbilling.com.br | VERO |
| @sigamat.com.br | VERO |
| @aviva.com.br | AVIVA |

| Domínio(s) | Cliente (pasta) | Contrato(s) / projeto | Destino |
|---|---|---|---|
| **palladiumhotelgroup.com** | PALLADIUM | 6807848 (PS_019_2023 - SUPORTE TAX ONE) | 1 contrato; pasta mês "01- Dezembro / 26" = **6822836** (saldos CT 34145502, CF 34145504, ABAP 34145505, GS 34145506 - 5h cada; constatado em 11/12 quando a Flávia moveu 34178059 para lá) |
| aviva.com.br | AVIVA | 6807837 (BPO CARGAS) e 6807836 (Suporte Tax One) | 2 contratos → triagem |
| grupocereal.com.br, **epiuse.com.br** | CEREAL | 6807838 | 1 contrato → pasta do mês ("01- Dezembro / 26" = 6811519; as atividades CEREAL foram movidas para lá manualmente — constatado em 08/12) |
| fiap.com.br, alura.com.br, **hiranoassessoria.com.br** | ALURA | 6807835 | 1 contrato; pasta mês "01- Dezembro / 26" = **6811505** (saldos CF 34088638 24h, CT 34088639 8h, GS 34088640 6h; atividades antigas movidas manualmente) |
| verointernet.com.br, **sigamat.com.br** (parceira Protheus da VERO), **ngbilling.com.br** | VERO | 6810337 (DF-E) e 6807834 (TAX ONE) | 2 contratos → triagem |
| la.logicalis.com, **weservice.pro**, **numenit.com** | Logicalis | 6807832 e 6760809 | 2 contratos → triagem |
| lojaeletrica.com.br | Loja Elétrica | 6812128 | 1 contrato → pasta do mês ("01 - Dezembro / 26" = 6812129) |
| cafbrasil.com.br, **ctrens.com.br** | CAF | 6807847 + 6830102 | **2 contratos desde 11/12** (6807847 Tax One, pasta "01- Dezembro / 26" = 6822823; e "PS - 000176_2025 - CAF - SUPORTE ONE SOURCE DFE" = 6830102, criado em 11/12, sem atividades de saldo) → **triagem**; ctrens = CAF (grupo cafmobility) — confirmado pelo usuário em 07/12 |
| despegar.com, decolar.com | DECOLAR | 6807833 ("PS_073_2026 - DECOLAR - SUPORTE DFe Saas_maio_26 à abril_27") | 1 contrato → pasta do mês ("08- Dezembro / 26" = 6811165; Jan/27 = 6811166) — confirmado pelo usuário em 07/12 |
| ey.com, br.ey.com, gds.ey.com, ar.ey.com | EY | 6807839 (Mercury Tax One), 6810385 (Mercury DF-E), 6807841 (Microsoft), 6807842 (PMI), 6807843 (Medtronic) | vários contratos → triagem (incluído em 08/12) |
| envu.com, **primeitbr.com.br** | ENVU | 6807844 (PS_204_2026 BPO TAX ONE) e 6817310 (PS_202_2026 Aditivo 2026/27) | 2 contratos → triagem (incluído em 08/12; e-mails da EY que tratam da ENVU também vão para a conversa ENVU) |
| sky.com.br, terceiro-sky.com.br | SKY | 6807850 ("PS_064_2026 - SKY - SUPORTE DF-E SAAS") | novos chamados → **triagem** (decisão do usuário em 07/12); a atividade 34138203 foi movida manualmente para o projeto em 04/12 e permanece lá |
| progressoprint.com.br | Progresso Copiadoras | — (nenhum contrato identificado) | → triagem (incluído em 09/12; 1º chamado: 34159985) |
| konicaminolta.com | KONICA | 6807845 ("PS_106_2022 - KONICA - Suporte DW e Onesource") | 1 contrato → pasta do mês ("01- Dezembro / 26" = 6811559) — incluído em 10/12 |

Observações:
- Projetos não aparecem como filhos de pasta na API: o nº de contratos é inferido pelos nomes dos projetos do cliente.
- Quando o mês de recebimento não tiver pasta no contrato, a atividade vai para a triagem com a observação na descrição.
- Atividades de saldo do contrato Loja Elétrica (Dez/26): CF 34091492 (50h) · GS 34091493 (8h).
- Atividades de saldo do contrato AVIVA BPO CARGAS (6807837, pasta "12- Dezembro / 26" = 6811197): CF-TAX ONE 34087181 (44h) · GS 34087182 (8h). Não há saldo CT nem Desenvolvimento nessa pasta.
- Atividades de saldo do contrato DECOLAR (6807833, pasta "08- Dezembro / 26" = 6811165): CF-DFe 34087109 (42h) · GS 34087110. Constatado em 16/12.
- Atividades de saldo do contrato CEREAL (6807838, pasta "01- Dezembro / 26" = 6811519): CF-TAX ONE 34088683 (80h) · ABAP 34088684 (16h) · GS 34088685 (16h).
- Atividades de saldo do contrato CAF (6807847, pasta "01- Dezembro / 26" = 6822823): CT 34145432 · CF 34145433 · ABAP 34145435 · GS 34145436 (5h cada).
- Atividades de saldo do contrato KONICA (6807845, pasta "01- Dezembro / 26" = 6811559): CF-TAX ONE 34088748 (16h) · ABAP 34088749 (4h) · GS 34088750 (4h).
- Atividades de saldo ENVU (pasta "02 - Dezembro / 26" = 6817312, para onde a Flávia moveu 34154082/34154083): CF 34115120 (720h) · GS 34115121 (144h).
- Horários: o Artia recusa apontamento do usuário da integração às 18:00 e no intervalo 12:00-13:00 ("Horário não permitido"); ao deslocar espelhos, usar horário comercial livre (pode dividir em partes).

## Regras implementadas

**Etapa 1 – e-mails**
- 1 atividade por conversa (assunto normalizado sem RE:/RES:/ENC:/FW:).
- Se já existe atividade da conversa no grupo 6681502 (busca por título) → acrescentar os novos e-mails ao fim da
  descrição (não criar outra).
- **Chamado encerrado não é reaberto** (regra do usuário de 29/12/2026). Na busca por título, conferir a situação
  (status true / status "Encerrado" 340005):
  - Existe atividade **aberta** da conversa (inclusive uma "(novo - DD/MM)" criada antes) → acrescentar nela, como acima.
  - Só existe atividade **encerrada** → não alterar a antiga; criar atividade nova com as regras normais de criação
    (pasta do mês do contrato ou triagem, estimativa, Flávia, Solicitante, "Processo triagem?" = Sim, Teams).
    - Título = assunto + " (novo - DD/MM)" (data da criação).
    - Vincular à antiga como relacionada (related_activity_ids).
    - Descrição começa com "Continuação do chamado encerrado "TÍTULO" (encerrado em DD/MM/AAAA)."
  - Exceção: se os e-mails novos forem só agradecimento/confirmação ("obrigado", "deu certo", "ok") sem novo pedido
    ou problema → não criar nada; apenas registrar no histórico da rotina.
- Se não existe: criar **somente se a conversa tiver e-mail do cliente** (não só internos J2R). Solicitante = nome do
  remetente do cliente (se o nome vier vazio, usar a parte local do e-mail).
- E-mails com credenciais/senhas não são copiados para o Artia.
- Título = assunto; Descrição = e-mails em ordem cronológica + rodapé `[Rotina Suporte] Criada automaticamente…`
  (marcador que identifica atividades da rotina); Responsável = Flávia Rossi; Solicitante = campo personalizado.
- Pasta do mês (1 contrato **ativo**): início = dia 1, término = último dia do mês, Tipo = CF, estimativa conforme Etapa 2.
- Triagem (2+ contratos ou sem pasta do mês): sem estimativa (saldo só se aplica quando a atividade for movida ao contrato).
- **Cliente com um único projeto e esse projeto encerrado** → a atividade fica na triagem "01. Chamados Recebidos
  (Triagem)" (6760487), mesmo havendo pasta do mês. Antes de criar na pasta do contrato, conferir o status do projeto
  (artia_show_project / artia_list_projects). Regra do usuário de 16/12/2026.
- **Toda atividade criada pela rotina** (pasta do contrato ou triagem, qualquer processo) recebe o campo personalizado
  "Processo triagem?" (hash 0978b7d306d05195730b959ec9e5b2e26f9eb1b0) = **"Sim"**, junto com o Solicitante — já no
  create; conferir no retorno e, se vier vazio, reenviar no update. Regra do usuário de 16/12/2026.
- Cliente identificado pelo domínio do remetente conforme as duas tabelas de mapeamento acima (domínios de
  parceiros/terceiros contam como cliente).
- **Particularidade da API:** ao *criar*, o Artia remove as quebras de linha e o travessão "–" do título. Criar com
  descrição curta e em seguida *atualizar* com a descrição completa usando `<br>` (o update preserva). Usar "-" no título.
- Notificação Teams (webhook do Power Automate, Adaptive Card; a URL fica só no prompt da tarefa agendada horária,
  nunca no repositório — trocada pelo novo fluxo em 16/12/2026; o resumo diário lê a URL dessa mesma tarefa):
  - Criada no contrato: "uma atividade foi criada para o cliente [Cliente], pela pessoa [Solicitante] no Projeto [Projeto]"
    (+ "CONTRATO NÃO POSSUI SALDO DE HORAS PARA EXECUÇÃO DA ATIVIDADE." quando saldo ≤ 0).
  - Triagem: "um ticket foi aberto pela pessoa [Solicitante] e pela empresa [Empresa] e aguarda triagem na pasta [Pasta]".
  - Atualizações de descrição não notificam.

**Etapa 2 – saldo por cargo** (cargo = Tipo de Atividade: CF / CT / ABAP / GS)
Referência: as **demais atividades da mesma pasta do contrato** (mês) com o mesmo Tipo de Atividade — sejam da
rotina ou criadas manualmente — exceto as atividades de saldo.
`saldo(cargo) = horas contratadas (estimado da atividade de saldo do cargo) − Σ consumo das demais atividades do cargo`
- consumo de atividade **encerrada** = **esforço real** (se encerrou com real menor que o estimado, a diferença volta
  ao saldo; se maior, abate o real).
- consumo de atividade **aberta** = maior entre estimado e real (reserva o estimado; abate o real se já passou).
- Não somar também o real da atividade de saldo (os espelhos da Etapa 3 já representam esse real — evita contar 2x).
  (Regra revista pelo usuário em 16/12/2026: substitui a fórmula anterior "estimado − real − reservas".)
- saldo ≥ 2h → estimativa 2h · 0 < saldo < 2h → estimativa = saldo · saldo ≤ 0 → sem estimativa
  + comentário "CONTRATO NÃO POSSUI SALDO DE HORAS PARA EXECUÇÃO DA ATIVIDADE." (e na notificação).
- Estimativa alterada manualmente (≠ 2h) → passa a reservar o novo valor.
- As atividades de saldo nunca têm o esforço estimado alterado. Recalcular a cada execução.
- **Atividade movida da triagem para a pasta do cliente** (regra do usuário de 16/12/2026): a cada execução, conferir a
  pasta atual das atividades da rotina criadas na triagem (lista "Atividades da rotina na triagem" abaixo). Se a
  atividade não estiver mais em 6760487 e estiver numa pasta de contrato, aplicar a Etapa 2 conforme o **Tipo de
  Atividade** dela (o que a Flávia definiu; se vazio, CF), usando a atividade de saldo do cargo e as demais atividades da
  pasta destino; preencher a estimativa (e, se faltarem, as datas do mês da pasta). Sem saldo → sem estimativa +
  comentário e notificação "sem saldo". Depois de tratada, retirar da lista. Se voltar a ser movida, recalcular.

#### Atividades da rotina na triagem (acompanhar até serem movidas)
34159985 (Progresso), 34294675 (Saertex - AJUDA URGENTE; saertex.com sem mapeamento), 34323111 (AVIVA - ERRO INTEGRAÇÃO NFCE TRACKER (novo - 31/12); continuação do 34320285 encerrado)
— e as que forem criadas na triagem daqui em diante. (Revisão única das que já tinham saído da triagem feita em 16/12 17:05.)
- Fora da triagem sem estimativa e sem como calcular: 34138203 (SKY, na raiz do projeto 6807850, sem pasta do mês nem
  atividades de saldo) e 34155296 (CAF, na raiz do projeto DFe 6830102, sem atividades de saldo) e 34243642 (CAF - IE do local de Entrega NF 5336; movida em 23/12 para a raiz do projeto DFe 6830102, sem atividades de saldo) — aguardam a Flávia.

**Etapa 3 – espelhamento de apontamentos**
- Apontamento em atividade da rotina → equipe do autor → duplica (data, início, duração, observação) na atividade de
  saldo do cargo da equipe, limitado ao que falta para o real chegar ao estimado.
- O espelho fica em nome do usuário da integração (a API não aponta em nome de terceiros).
- Se a equipe do autor mudar, o espelho é movido para a atividade de saldo da equipe atual.
- Manter o mapa de espelhos abaixo para não duplicar.

#### Mapa de apontamentos espelhados
| Origem (atividade/apontamento) | Destino (saldo/apontamento) | Horas |
|---|---|---|
| 34023217 / 29207528 (teste ARTIA) | ABAP 34022717 / 29207590 | 3h — pasta de teste ARTIA removida em dez/26 |
| 34133963 / 29411828 (Lucimara, CF, 03/12 16:00) | CF-TAX ONE 34087181 / 29412645 (AVIVA BPO CARGAS Dez/26) | 1h |
| 34149813 / 29412899 (Flávia, equipe Gerente Suporte, 07/12 09:30) | GS 34145436 / 29413655 (CAF Dez/26) | 1h |
| 34133960 / 29416333 (Gabriela, CF, 02/12 14:00) | CF-TAX ONE 34088683 / 29416562 (CEREAL Dez/26) | 1h |
| 34133960 / 29416369 (Gabriela, CF, 02/12 16:30) | CF-TAX ONE 34088683 / 29416564 (CEREAL Dez/26) | 1h |
| 34138204 / 29416974 (Gabriela, CF, 01/12 09:30) | CF-TAX ONE 34088683 / 29417149 (CEREAL Dez/26) | 0,5h |
| 34133964 / 29425526 (Lucimara, CF, 09/12 09:45) | CF 34088638 / 29425614 (ALURA Dez/26) | 1h |
| 34149813 / 29425657 (Lucimara, CF, 07/12 10:00) | CF 34145433 / 29426130 (CAF Dez/26; início 10:30 por conflito com 29413655) | 0,5h |
| 34155298 / 29426555 (Deocleciano, ABAP, 04/12 11:30) | ABAP 34088473 / 29426746 (Logicalis "11- Dezembro / 26" 6811442) | 0,5h |
| 34155298 / 29436939 (Deocleciano, ABAP, 07/12 14:30) | ABAP 34088473 / 29436950 (Logicalis 6811442) | 1h |
| 34133953 / 29436936 (Deocleciano, ABAP, 10/12 09:00) | **PENDENTE** - ABAP 34088473 recusou ("Limite de apontamento por esforço estimado excedido") | 3h |
| 34178059 / 29440315 (Flávia, GS, 11/12 10:30) | GS 34145506 / 29440505 (PALLADIUM 6822836) | 0,5h |
| 34178059 / 29440637 (Lucimara, CF, 11/12 10:30) | CF 34145504 / 29440851 (PALLADIUM 6822836; espelho às 11:00 para não sobrepor 29440505) | 0,5h |
| 34180324 / 29442528 (Flávia, GS, 11/12 13:30; atividade criada manualmente pela Flávia) | GS 34145506 / 29443136 (PALLADIUM 6822836) | 0,5h |
| 34154083 / 29445510 (Gabriela, CF, 10/12 15:30) | CF 34115120 / 29445733 (ENVU) | 2,5h |
| 34154083 / 29445422 (Gabriela, CF, 08/12 14:30) | CF 34115120 / 29445734 | 3,5h |
| 34154082 / 29445390 (Gabriela, CF, 07/12 16:00) | CF 34115120 / 29445735 | 2h |
| 34154083 / 29445373 (Gabriela, CF, 11/12 13:00) | CF 34115120 / 29445737 | 0,5h |
| 34135514 / 29445339 (Gabriela, CF, 11/12 15:00) | CF 34088472 / 29445738 (Logicalis 6811442) | 2,5h |
| 34135514 / 29445123 (Gabriela, CF, 03/12 10:00) | CF 34088472 / 29445739 | 0,5h |
| 34133970 / 29479378 (Lucimara, CF, 01/12 09:00, lançado em 17/12) | CF-TAX ONE 34087181 / 29479772 (09:00) + 29479770 (10:00) + 29479771 (17:00) + 29479773 (17:30) (AVIVA BPO CARGAS 6811197; dividido por conflito com 29417149 e espelhos ENVU de 01/12) | 2,5h + **0,5h PENDENTE** (sem horário livre em 01/12: Artia recusou 08:00 e 08:30) |
| 34154083 / 29445263 (Gabriela, CF, 03/12 16:00) | CF 34115120 / 29445740 (às 14:00) | 2h |
| 34154083 / 29445278 (Gabriela, CF, 07/12 09:00) | CF 34115120 / 29445749 (09:00 0,5h) + 29445758 (11:00 1h) | 1,5h |
| 34154083 / 29445380 (Gabriela, CF, 07/12 14:30) | CF 34115120 / 29445760 (13:00 0,5h) + 29445761 (15:30 0,5h) | **1h de 1,5h - 0,5h PENDENTE** (sem horário livre do usuário da integração em 07/12) |
| 34135514 / 29445189 (Gabriela, CF, 09/12 14:00) | CF 34088472 / 29445763 (09:00 0,75h) + 29445765 (15:45 0,25h) | 1h |
| 34154083 / 29445424 (Gabriela, CF, 09/12 09:00) | CF 34115120 / 29445766 (13:00) | **0,5h de 3h - 2,5h PENDENTES** (sem horário livre do usuário da integração em 09/12) |
| 34160911 / 29445829 (Gabriela, CF, 10/12 10:30) | CF 34115120 / 29446399 (ENVU) | 1,5h |
| 34160911 / 29445844 (Gabriela, CF, 10/12 13:00) | CF 34115120 / 29446400 | 0,5h |
| 34155988 / 29428523 (Deocleciano, ABAP, 09/12 16:00) | ABAP 34088684 / 29428803 (CEREAL Dez/26) | 2h |
| 34153598 / 29428922 (Deocleciano, ABAP, 04/12 14:00) | ABAP 34094062 / 29428970 (EY "01- Dezembro / 26" 6812767) | 1h |
| 34153598 / 29428848 (Deocleciano, ABAP, 07/12 13:30) | ABAP 34094062 / 29428971 (EY 6812767) | 1h |
| 34153598 / 29428846 (Deocleciano, ABAP, 09/12 13:30) | ABAP 34094062 / 29428972 (EY 6812767) | 1h |
| 34154083 / 29430846 (Gabriela, CF, 01/12 11:00) | CF 34115120 / 29431182 (ENVU "02 - Dezembro / 26" 6817312) | 1h |
| 34154083 / 29430992 (Gabriela, CF, 01/12 13:00) | CF 34115120 / 29431183 (ENVU 6817312) | 4h |
| 34155988 / 29431033 (Gabriela, CF, 09/12 15:30-18:00) | CF-TAX ONE 34088683 / 29431186 (10:45, 1,25h) + 29431187 (14:30, 1,25h) (CEREAL; dividido por conflito de horário e "Horário não permitido" às 18:00 e 12:00-13:00) | 2,5h |
| 34179006 / 29498603 (Gabriela, CF, 02/12 10:30) | CF 34088472 / 29498677 (Logicalis 6811442) | 1,5h |
| 34176886 / 29498662 (Gabriela, CF, 02/12 15:00) | CF 34088472 / 29498678 (Logicalis 6811442) | 1,5h |
| 34179006 / 29498591 (Gabriela, CF, 01/12 10:00) | - | **0,5h PENDENTE** (01/12 sem horário livre do usuário da integração) |
| 34135514 / 29498593 (Gabriela, CF, 01/12 10:30) | - | **0,5h PENDENTE** (01/12 sem horário livre) |
| 34179006 / 29498598 (Gabriela, CF, 01/12 17:00) | - | **1h PENDENTE** (01/12 sem horário livre) |
| 34138204 / 29506320 (Gabriela, CF, 02/12 09:30) | CF-TAX ONE 34088683 / 29507056 (CEREAL 6811519) | 1h |
| 34138204 / 29506330 (Gabriela, CF, 02/12 17:30) | CF-TAX ONE 34088683 / 29507057 (CEREAL) | 0,5h |
| 34133959 / 29506358 (Gabriela, CF, 22/12 14:30) | CF-TAX ONE 34088683 / 29507058 (CEREAL) | 0,5h |
| 34133959 / 29506363 (Gabriela, CF, 16/12 09:00) | CF-TAX ONE 34088683 / 29507059 (CEREAL) | 1h |
| 34133959 / 29506395 (Gabriela, CF, 17/12 15:30) | CF-TAX ONE 34088683 / 29507060 (CEREAL) | 0,5h |
| 34133959 / 29506450 (Gabriela, CF, 18/12 09:30) | CF-TAX ONE 34088683 / 29507061 (CEREAL) | 1,5h |
| 34133959 / 29506465 (Gabriela, CF, 21/12 13:00) | CF-TAX ONE 34088683 / 29507062 (CEREAL) | 2h |
| 34155299 / 29506484 (Gabriela, CF, 03/12 09:00) | CF-TAX ONE 34094061 / 29507070 (EY 6812767) | 1h |
| 34153598 / 29506536 (Gabriela, CF, 16/12 14:30) | CF-TAX ONE 34094061 / 29507071 (EY) | 1h |
| 34153599 / 29506544 (Gabriela, CF, 18/12 14:30) | CF-TAX ONE 34094061 / 29507072 (EY) | 0,5h |
| 34153599 / 29506549 (Gabriela, CF, 22/12 10:30) | CF-TAX ONE 34094061 / 29507074 (EY) | 0,5h |
| 34133949 / 29506554 (Gabriela, CF, 03/12 10:30) | CF 34091492 / 29507075 (Loja Elétrica 6812129) | 0,5h |
| 34133949 / 29506566 (Gabriela, CF, 03/12 14:30-16:00) | CF 34091492 / 29507076 (11:00, 1h) + 29507078 (13:00, 0,5h) (Loja Elétrica; dividido por conflito) | 1,5h |
| 34133949 / 29506572 (Gabriela, CF, 04/12 15:00) | CF 34091492 / 29507079 (Loja Elétrica) | 2h |
| 34133949 / 29506585 (Gabriela, CF, 15/12 15:30) | CF 34091492 / 29507081 (Loja Elétrica) | 2,5h |
| 34133949 / 29506605 (Gabriela, CF, 16/12 15:30) | CF 34091492 / 29507082 (Loja Elétrica) | 0,5h |
| 34133949 / 29506578 (Gabriela, CF, 09/12 13:00) | - | **1h PENDENTE** (09/12 sem horário livre do usuário da integração) |
| 34176886 / 29507139 (Gabriela, CF, 03/12 11:00) | CF 34088472 / 29507688 (Logicalis 6811442; deslocado para 17:00 por conflito) | 1h |
| 34133951 / 29508843 (Marcelo Garcia, CT, 01/12 08:00 4h) | - | **4h PENDENTE** (pasta VERO DF-E não tem atividade de saldo CT; só CF-DFe e GS-DFe; atividade movida em 22/12 para "09- Dezembro / 26" 6811472) |
| 34133951 / 29508847 (Marcelo Garcia, CT, 02/12 08:00 4h) | - | **4h PENDENTE** (idem) |
| 34308736 / 29508990 (Marcelo Garcia, CT, 21/12 08:00 4h - Decolar) | - | **4h PENDENTE** (pasta DECOLAR 6811165 não tem atividade de saldo CT; só CF-DFe 34087109 e GS 34087110) |
| 34179006 / 29511500 (Gabriela, CF, 04/12 13:00-15:00) | CF 34088472 / 29511750 (13:00 1h) + 29511751 (17:00 1h) (Logicalis 6811442; dividido por conflito) | 2h |
| 34242860 / 29511734 (Gabriela, CF, 08/12 08:00-12:00) | CF 34088472 / 29511752 (09:00 3h) + 29511753 (13:00 1h) (Logicalis; início antes das 09:00 não permitido) | 4h |
| 34179006 / 29511233 (Gabriela, CF, 09/12 17:30) | - | **0,5h PENDENTE** (09/12 sem horário livre do usuário da integração) |
| 34136625 / 29511333, 29511336, 29511339, 29511343, 29511345 (Marcelo Garcia, CT, 09/12 a 15/12, 2h+2h+2h+2h+4h - Decolar) | - | **12h PENDENTES** (DECOLAR 6811165 sem atividade de saldo CT) |
| 34213712 / 29511358 (Marcelo Garcia, CT, 16/12 13:00 4h) e 29511363 (21/12 13:00 4h) - Decolar | - | **8h PENDENTES** (idem) |
| 34177157 / 29511353 (Marcelo Garcia, CT, 11/12 10:00 1h - VERO Florianópolis) | - | **1h PENDENTE** (VERO 6811472 sem atividade de saldo CT) |
| 34154083 / 29511746 (Gabriela, CF, 08/12 14:00) | CF 34115120 / 29512433 (ENVU 6817312) | 0,5h |
| 34154083 / 29521733 (Gabriela, CF, 23/12 09:00) | CF 34115120 / 29522019 (ENVU 6817312) | 1h |
| 34154082 / 29521673 (Gabriela, CF, 16/12 16:00) | CF 34115120 / 29522020 | 1,5h |
| 34154083 / 29521507 (Gabriela, CF, 14/12 11:00) | CF 34115120 / 29522022 | 1h |
| 34154083 / 29521520 (Gabriela, CF, 14/12 14:00-18:30) | CF 34115120 / 29522023 (14:00 4h) + 29522024 (09:00 0,5h) (fim após 18:00, dividido) | 4,5h |
| 34308589 / 29521968 (Gabriela, CF, 15/12 08:00-11:30) | CF 34115120 / 29522025 (09:00 3h) + 29522026 (13:00 0,5h) | 3,5h |
| 34308589 / 29521688 (Gabriela, CF, 16/12 17:30-19:00) | CF 34115120 / 29522028 (17:30 0,5h) + 29522029 (10:00 1h) | 1,5h |
| 34154083 / 29521501 (Gabriela, CF, 11/12 08:00-11:30) | CF 34115120 / 29522030 (09:00 1,5h) + 29522031 (11:30 0,5h) + 29522032 (14:00 1h) + 29522033 (17:30 0,5h) | 3,5h |
| 34160911 / 29521387 (Gabriela, CF, 10/12 08:00-10:00) | CF 34115120 / 29522034 (09:00 1,5h) + 29522035 (13:30 0,5h) | 2h |
| 34135513 / 29521761 (Gabriela, CF, 02/12 18:00) | CF 34091492 / 29522036 (Loja Elétrica 6812129; deslocado para 13:00) | 0,5h |
| 34154083 / 29521370 (Gabriela, CF, 07/12 08:00 1h) | - | **1h PENDENTE** (07/12 sem horário livre do usuário da integração) |
| 34207929 / 29521717 (Gabriela, CF, 28/12 10:00 2h - ENVU Aditivo 6817310) | - | **2h PENDENTES** (pasta do Aditivo ENVU 6817310 não tem atividade de saldo) |
| 34179006 / 29522201 (Gabriela, CF, 14/12 10:00) | CF 34088472 / 29522258 (Logicalis 6811442) | 1h |
| 34176886 / 29522200 (Gabriela, CF, 14/12 09:00) | CF 34088472 / 29522259 (09:30 0,5h) + 29522260 (13:00 0,5h) | 1h |
| 34201708 / 29522207 (Gabriela, CF, 14/12 08:30) | CF 34088472 / 29522261 (13:30) | 0,5h |
| 34176887 / 29522208 (Gabriela, CF, 15/12 11:30) | CF 34088472 / 29522262 (13:30) | 0,5h |
| 34176887 / 29522209 (Gabriela, CF, 15/12 13:00) | CF 34088472 / 29522263 (14:00) | 1h |
| 34242860 / 29522213 (Gabriela, CF, 18/12 11:00) | CF 34088472 / 29522264 | 0,5h |
| 34242860 / 29522231 (Gabriela, CF, 18/12 13:00) | CF 34088472 / 29522265 | 1,5h |
| 34242860 / 29522233 (Gabriela, CF, 18/12 15:00 1h) | - | **1h PENDENTE** (Artia: "Limite de apontamento por esforço estimado excedido" em CF 34088472) |
| 34135514 / 29522222 (Gabriela, CF, 22/12 11:30 0,5h) | - | **0,5h PENDENTE** (idem, limite do estimado em CF 34088472) |
| 34179006 / 29522187 (Gabriela, CF, 07/12 11:30 0,5h) | - | **0,5h PENDENTE** (07/12 sem horário livre) |
| 34176887 / 29522196 (Gabriela, CF, 11/12 11:30 0,5h) | - | **0,5h PENDENTE** (11/12 sem horário livre) |
| 34179006 / 29522199 (Gabriela, CF, 11/12 17:30-18:30 1h) | - | **1h PENDENTE** (11/12 sem horário livre) |
| 34138204 / 29522162 (Gabriela, CF, 03/12 18:00-19:00) | CF-TAX ONE 34088683 / 29522266 (13:30 0,5h) | 0,5h + **0,5h PENDENTE** (03/12 sem outro horário livre) |
| 34155988 / 29522172 (Gabriela, CF, 16/12 10:30-12:00) | CF-TAX ONE 34088683 / 29522267 (11:00 1h) + 29522268 (13:00 0,5h) (CEREAL 6811519) | 1,5h |
| 34138204 / 29522176 (Gabriela, CF, 16/12 13:00) | CF-TAX ONE 34088683 / 29522269 (13:30) | 1h |
| 34308589 / 29522114 (Gabriela, CF, 17/12 10:30) | CF 34115120 / 29522270 (ENVU 6817312) | 1,5h |
| 34308589 / 29522116 (Gabriela, CF, 17/12 14:00) | CF 34115120 / 29522271 | 1,5h |
| 34313312 / 29522110 (Flávia, GS, 23/12 15:30) | GS-DFe 34088530 / 29522272 (VERO DF-E 6811472) | 0,5h |
| 34313312 / 29522118 (Flávia, GS, 28/12 08:30) | GS-DFe 34088530 / 29522273 (09:00) | 0,5h |
| 34154083 / 29522361 (Gabriela, CF, 15/12 08:00-11:30 3,5h) | **= espelhos 29522025 + 29522026** (o apontamento 29521968 foi excluído pela consultora e relançado como 29522361 na atividade 34154083; não duplicar) | 3,5h |
| 34211640 / 29522300 (Gabriela, CF, 17/12 16:00) | CF-TAX ONE 34088683 / 29522606 (CEREAL 6811519) | 2h |
| 34211642 / 29522339 (Gabriela, CF, 21/12 15:00) | CF-TAX ONE 34088683 / 29522607 | 2h |
| 34211640 / 29522306 (Gabriela, CF, 22/12 09:30) | CF-TAX ONE 34088683 / 29522608 | 1h |
| 34211640 / 29522312 (Gabriela, CF, 22/12 11:00) | CF-TAX ONE 34088683 / 29522609 | 0,5h |
| 34211640 / 29522317 (Gabriela, CF, 23/12 10:00) | CF-TAX ONE 34088683 / 29522610 | 2h |
| 34133949 / 29522441 (Gabriela, CF, 22/12 13:00) | CF 34091492 / 29522611 (Loja Elétrica 6812129) | 0,5h |
| 34133949 / 29522442 (Gabriela, CF, 22/12 15:30) | CF 34091492 / 29522612 | 2,5h |
| 34133949 / 29522431 (Gabriela, CF, 23/12 13:00) | CF 34091492 / 29522613 | 0,5h |
| 34133949 / 29522434 (Gabriela, CF, 23/12 18:00) | CF 34091492 / 29522614 (deslocado para 13:30) | 0,5h |
| 34155299 / 29522447 (Gabriela, CF, 03/12 08:30 0,5h - EY) | - | **0,5h PENDENTE** (03/12 sem horário livre do usuário da integração) |
| Logicalis 6811442 / 29522403 (04/12 1h), 29522351 (17/12 1h), 29522414 (17/12 0,5h), 29522418 (17/12 0,5h), 29522374 (21/12 2h), 29522382 (22/12 1h), 29522387 (22/12 0,5h) (Gabriela, CF) | - | **6,5h PENDENTES** (CF 34088472 atingiu o limite do esforço estimado) |
| 34206984 / 29522689 (Flávia, GS, 18/12 11:00-12:00 - "Aviva - Gestão de Atividades Suporte") | GS 34087182 / 29522940 (11:30 0,5h) + 29522941 (15:00 0,5h) (AVIVA 6811197) | 1h |
| 34206984 / 29522698 (Flávia, GS, 09/12 14:30 0,5h) | - | **0,5h PENDENTE** (09/12 sem horário livre do usuário da integração) |
| 34206340 / 29522668 (Flávia, GS, 09/12 11:30 0,5h - "ALURA - Gestão Suporte") | - | **0,5h PENDENTE** (09/12 sem horário livre; destino seria GS 34088640) |
| 34206296 "Atividades Internas" (pasta 6835232, projeto interno J2R) / 20 apontamentos da Flávia (29522713 a 29522870, 01/12 a 28/12, 13,5h) | - | não espelhar: atividade interna, sem contrato nem atividade de saldo |
| 34206296 "Atividades Internas" / 29523047, 29523052, 29523063, 29523070 (Flávia, 2,5h) | - | não espelhar: atividade interna |
| 34153597 (CAF DFe, raiz do projeto 6830102) / 13 apontamentos da Flávia 29523107 a 29523161 (04/12 a 21/12, 7h) | - | **7h PENDENTES** (projeto CAF DFe 6830102 sem atividades de saldo) |
| 34318106 "Cereal - Gestão de atividades" (CEREAL 6807838) / 29525247 (Flávia, 02/12 13:00-14:00, 1h) | CEREAL GS 34088685: 29525477 (02/12 13:30-14:00) + 29525478 (02/12 09:00-09:30) | espelhado em 2 partes (deslocado por conflito) |
| 34318106 / 29525242 (01/12 0,5h), 29525248 (02/12 0,5h), 29525253 (03/12 0,5h), 29525255 (09/12 0,5h), 29525256 (09/12 1h) - Flávia | - | **3h PENDENTES** (dias 01, 02, 03 e 09/12 lotados para o usuário da integração) |
| CAF DFe 6830102 / 8 apontamentos da Flávia 29525263 a 29525402 (04/12 a 09/12, 5,5h; atividades 34207024, 34155296, 34149813) | - | **5,5h PENDENTES** (CAF DFe sem atividades de saldo) |
| 34216749 (CAF DFe 6830102) / 29526316 (Flávia, 14/12 13:00 0,5h) | - | **0,5h PENDENTE** (CAF DFe sem saldo) |
| AVIVA 6811197 / 8 apontamentos da Lucimara (CF): 29526423 (01/12 13:00 3h), 29526440 (01/12 16:00 2h), 29526497, 29526504, 29526524, 29526550, 29526580 (02/12, 8h no total), 29526741 (09/12 14:30 1h) - atividades 34133966, 34133969, 34133963, 34133962, 34133965, 34157204 | - | **14h PENDENTES** (01, 02 e 09/12 lotados para o usuário da integração) |
| 34153597 (CAF DFe 6830102) / 29526740 (Welder, 21/12 15:00 2h) e 29526744 (Welder, 29/12 13:00 1h) | - | **3h PENDENTES** (CAF DFe sem saldo) |
| 34173477 / 29526760 (Lucimara, CF, 10/12 16:00 2h - AVIVA) | CF-TAX ONE 34087181 / 29527050 (10/12 14:00-15:30, deslocado) | 1,5h; **0,5h PENDENTE** (10/12 lotado) |
| AVIVA 6811197 / 29526785 (Lucimara, 07/12 15:00 3h, 34150313) e 29526792 (Lucimara, 08/12 15:00 3h, 34151089) | - | **6h PENDENTES** (07 e 08/12 lotados) |
| 34135514 / 29526835 (Gabriela, CF, 29/12 11:30 0,5h - Logicalis) | - | **0,5h PENDENTE** (CF 34088472 Logicalis: limite de esforço estimado excedido) |
| Flávia (GS) - 29527289 (VERO 34133951, 01/12 09:30 0,5h), 29527299 (ENVU 34154083, 01/12 13:00 0,5h), 29527295 (Loja Elétrica 34133949, 02/12 11:00 0,5h), 29527297 (Loja Elétrica 34135513, 03/12 11:00 0,5h) | - | **2h PENDENTES** (01, 02 e 03/12 lotados para o usuário da integração) |
| Flávia - 29527294 (EY 34155299, 02/12 10:30 0,5h) | - | **0,5h PENDENTE** (EY sem saldo GS; 02/12 lotado) |
| Flávia - 29527301 (SKY 34138203, 03/12 14:00 0,5h) | - | **0,5h PENDENTE** (SKY sem pasta do mês/saldo) |
| Flávia - 29527177 (CAF DFe 34193975, 28/12 15:30 2h) | - | **2h PENDENTES** (CAF DFe sem saldo) |
| Flávia - 29527291, 29527293, 29527296, 29527300 (atividade interna 34197198, pasta 6767786, 3h) | - | não espelhados (atividade interna J2R, sem contrato de cliente) |
| 34311088 / 29527309 (Flávia, GS, 04/12 15:00 0,5h - VERO) | GS-DFe 34088530 / 29527714 (VERO DF-E 6811472; deslocado para 09:00) | 0,5h |
| 34206340 / 29527307 (Flávia, GS, 04/12 13:30 0,5h - ALURA) | GS 34088640 / 29527716 (ALURA 6811505; deslocado para 09:30) | 0,5h |
| 34153598 / 29527355 (Flávia, GS, 15/12 11:30 0,5h - EY) | GS 34094063 / 29527717 (EY 6812767; deslocado para 15:00) | 0,5h |
| 34207032 / 29527369 (Flávia, GS, 17/12 16:00-18:00 2h - CAF "Gestão Suporte Tax One") | GS 34145436 / 29527719 (09:00 1,5h) + 29527720 (13:00 0,5h) (CAF Dez/26 6822823; dividido) | 2h |
| 34245776 / 29527372 (Flávia, GS, 18/12 14:30 1h - EY) | GS 34094063 / 29527721 (EY; deslocado para 15:30) | 1h |
| 34207032 / 29527375 (Flávia, GS, 21/12 14:00 0,5h - CAF) | GS 34145436 / 29527722 (CAF Dez/26; deslocado para 09:00) | 0,5h |
| 34308736 / 29527379 (Flávia, GS, 22/12 14:00 0,5h - Decolar) | GS 34087110 / 29527723 (DECOLAR 6811165) | 0,5h |
| 34135514 / 29527378 (Flávia, GS, 22/12 13:00-14:00 1h - Logicalis) | GS 34088475 / 29527724 (13:30 0,5h) + 29527725 (11:30 0,5h) (Logicalis 6811442; dividido) | 1h |
| 34245776 / 29527377 (Flávia, GS, 22/12 10:30 0,5h - EY) | GS 34094063 / 29527726 (EY; deslocado para 09:00) | 0,5h |
| 34311088 / 29527383 (Flávia, GS, 23/12 16:00 0,5h - VERO) | GS-DFe 34088530 / 29527727 | 0,5h |
| 34311088 / 29527382 (Flávia, GS, 23/12 13:00 1h - VERO) | GS-DFe 34088530 / 29527728 (deslocado para 14:00) | 1h |
| 34313896 / 29527388 (Flávia, GS, 28/12 14:30 0,5h - VERO) | GS-DFe 34088530 / 29527729 | 0,5h |
| 34135514 / 29527386 (Flávia, GS, 28/12 13:00 1h - Logicalis) | GS 34088475 / 29527730 (Logicalis 6811442) | 1h |
| Flávia (GS) - 03/12: 29527302, 29527303 (Loja Elétrica 34133949) | - | **1,5h PENDENTES** (03/12 lotado; destino GS 34091493) |
| Flávia - 29527310 (ALURA 34206340, 07/12 09:00 0,5h) | - | **0,5h PENDENTE** (07/12 lotado) |
| Flávia - 08/12: 29527319 (VERO 34156730 1,5h), 29527318 (Logicalis 34155298 0,5h), 29527316 (ENVU 34154082 0,5h), 29527315 (ENVU 34154083 1h), 29527314 (EY 34153598 0,5h) | - | **4h PENDENTES** (08/12 lotado) |
| Flávia - 09/12: 29527324 (Loja Elétrica 34133949 0,5h), 29527320 (VERO 34156730 0,5h) | - | **1h PENDENTE** (09/12 lotado) |
| Flávia - 10/12: 29527336, 29527331 (VERO), 29527330 (KONICA 34173666), 29527329, 29527325 (Logicalis) - 0,5h cada | - | **2,5h PENDENTES** (10/12 lotado) |
| Flávia - 11/12: 29527346 (Logicalis 34179006), 29527343, 29527339 (Loja Elétrica 34178058), 29527342, 29527338, 29527337 (PALLADIUM) | - | **3,5h PENDENTES** (11/12 lotado) |
| Flávia - 14/12: 29527350 (Logicalis 34179006 1h), 29527347 (PALLADIUM 34179475 0,5h) | - | **1,5h PENDENTES** (14/12 lotado) |
| Flávia - 29527354 (CAF 34207032, 15/12 10:30 1h) | - | **1h PENDENTE** (15/12 sem horário livre) |
| CAF DFe 6830102 / Flávia 29527371, 29527365, 29527361, 29527360, 29527357, 29527352, 29527351, 29527332, 29527327 | - | **8h PENDENTES** (CAF DFe sem saldo) |
| Triagem / Flávia 29527374 (Saertex 34294675 1h), 29527334, 29527323 (Progresso 34159985, 0,5h cada) | - | **2h PENDENTES** (triagem / sem contrato) |
| Flávia - 29527304 (SKY 34138203, 03/12 0,5h) | - | **0,5h PENDENTE** (SKY sem saldo) |
| Flávia - 29527359, 29527345 (Sucafina 34182286, projeto 6807846) | - | **1h PENDENTE** (GS 34070851 do contrato Sucafina encerrada) |
| Flávia - 29527356 (Puratos 34207930, pasta 6837801, 0,5h) | - | **0,5h PENDENTE** (Puratos sem saldo) |
| Flávia - 29527464, 29527462, 29527461, 29527454 (lançados direto em Loja Elétrica GS 34091493, 2,5h) | - | não espelhar: já na atividade de saldo |
| Flávia - lançados direto nas GS da raiz dos contratos: 34070726 "GS" Logicalis 6807832 (29527481, 479, 476, 475, 472, 469, 468, 467, 466, 463, 459, 457, 456 - 6,5h); 34070779 "GS-TAX ONE" VERO Tax One 6807834 (29527480, 478, 460, 458 - 2h); 34070846 "GS" ENVU 6807844 (29527477, 473, 471, 470, 465 - 2,5h) | - | não espelhar: já na atividade de saldo GS do contrato (11h) |
| 34197198 (interna, pasta 6767786) / Flávia 29527385, 384, 381, 380, 376, 373, 370, 368, 367, 364, 362, 358, 353, 348, 344, 341, 333, 326, 321, 317, 312, 311, 305 (14h) | - | não espelhar: atividade interna |
| 34206296 "Atividades Internas" / 29527306 (Flávia, 04/12 3h) | - | não espelhar: atividade interna |
| 34319372 / 29528359 (Flávia, GS, 29/12 13:00 0,5h - PALLADIUM) | GS 34145506 / 29528549 (PALLADIUM 6822836) | 0,5h |
| 34319372 / 29528370 (Flávia, GS, 29/12 15:30 0,5h - PALLADIUM) | GS 34145506 / 29528550 (PALLADIUM 6822836) | 0,5h |
| Triagem / Flávia 29528461 (34319810 VERO NFS-e, 29/12 15:00 0,5h) | - | **0,5h PENDENTE** (triagem) |
| Marcelo Garcia (CT) - DECOLAR 6811165: 29529152 (34319126, 29/12 08:00 2h), 29529131 (34213712, 28/12 10:00 2h), 29529112 (34136625, 23/12 08:00 4h) | - | **8h PENDENTES** (DECOLAR sem atividade de saldo CT) |
| 34143275 / 29529472 (Lucimara, CF, 04/12 17:00 1h - ALURA) | CF 34088638 / 29529533 (ALURA 6811505; deslocado para 10:00) | 1h |
| Lucimara (CF) - ALURA 03/12: 29529452 (34133968, 10:00 1h), 29529422 (34133964, 13:00 2h) | - | **3h PENDENTES** (03/12 lotado; destino CF 34088638) |
| Marcelo Garcia (CT) - 29529162 (VERO DF-E 34311088, 23/12 16:00 2h) | - | **2h PENDENTES** (VERO DF-E sem saldo CT) |
| Lucimara (CF) - ALURA: 29529545 (34133952, 07/12 11:00 0,5h), 29529553 (34159347, 09/12 13:00 0,5h) | - | **1h PENDENTE** (07/12 e 09/12 lotados; destino CF 34088638) |
| Lucimara (CF) - Sonaca/Alestis 6829819: 29529640 (34219094, 08/12 11:00 1h), 29529625 (34217253, 17/12 10:00 0,5h) | - | não espelhado (pasta sem atividade de saldo) |
| Marcelo Garcia (CT) - VERO DF-E 34313896: 29529646 (28/12 13:00 4h), 29529649 (29/12 13:00 3,5h) | - | **7,5h PENDENTES** (VERO DF-E sem saldo CT) |
| 34319372 / 29529697 (Lucimara, CF, 29/12 15:00 1h - PALLADIUM) | CF 34145504 / 29529702 (PALLADIUM 6822836; deslocado para 14:00) | 1h |
| Marcelo Garcia (CT) - 29529651 (VERO DF-E 34311088, 28/12 08:00 2h) | - | **2h PENDENTES** (VERO DF-E sem saldo CT) |
| Lucimara (CF) - Logicalis 34319811 / 29529713 (29/12 16:00 2h) | - | **2h PENDENTES** (CF 34088472: "Limite de apontamento por esforço estimado excedido") |
| Lucimara (CF) - Loja Elétrica 34178058: 29529703 (11/12 15:00 1h), 29529706 (11/12 17:30 0,5h), 29529709 (11/12 16:00 0,5h) | - | **2h PENDENTES** (11/12 lotado; destino CF 34091492) |
| Lucimara (CF) - Alestis/Sonaca 6829819 e 6829810: 29529716 (15/12 4h), 29529717 (16/12 2h), 29529719 (17/12 1h), 29529729 (17/12 0,5h), 29529734 (34320348, 17/12 3h) | - | não espelhado (contrato sem atividade de saldo) |
| Lucimara (CF) - FIAP implantação 6863136 (34320308): 29529714 (08/12 0,5h), 29529715 (11/12 1h), 29529737 (14/12 1h) | - | não espelhado (projeto de implantação, sem saldo de suporte) |
| Lucimara (CF) - AVIVA: 29529757 (34133967, 03/12 09:00 1h), 29529765 (34157204, 09/12 13:30 1h) | - | **2h PENDENTES** (03/12 e 09/12 lotados; destino CF-TAX ONE 34087181) |
| Lucimara (CF) - Loja Elétrica 29529762 (34178058, 14/12 09:00 0,5h); ALURA 29529740 (34133952, 07/12 10:30 0,5h) | - | **1h PENDENTE** (14/12 e 07/12 lotados) |
| Lucimara (CF) - Sonaca 29529739 (17/12 0,5h); FIAP implantação 29529738 (15/12 0,5h) | - | não espelhado (sem atividade de saldo) |
| 34320285 / 29530967 (Flávia, GS, 29/12 18:30 0,5h - AVIVA) | GS 34087182 / 29531337 (AVIVA 6811197; deslocado para 17:00) | 0,5h |
| 34320840 / 29530933 (Flávia, GS, 30/12 08:30 0,5h - PALLADIUM; atividade manual na raiz do contrato 6807848) | GS 34145506 / 29531338 (PALLADIUM 6822836; deslocado para 09:00) | 0,5h |
| 34320840 / 29530938 (Flávia, GS, 30/12 10:30 0,5h - PALLADIUM) | GS 34145506 / 29531339 (PALLADIUM 6822836) | 0,5h |
| Saertex 6863206 (34320662 manual; 34294675 movida da triagem): Flávia 29530773, 29530807, 29530842 (1,5h); Welder 29530983 (0,5h) | - | não espelhado (pasta sem atividade de saldo; Welder fora das equipes) |
| 34319810 / 29531532 (Flávia, GS, 30/12 11:00 0,5h - VERO DF-E) | GS-DFe 34088530 / 29531808 (VERO DF-E 6811472) | 0,5h |
| 34311089 / 29532330 (Lucimara, CF, 23/12 10:00 1h - AVIVA) | CF-TAX ONE 34087181 / 29532390 (AVIVA 6811197; deslocado para 16:30) | 1h |
| 34321099 / 29532359 (Flávia, GS, 30/12 11:30 0,5h - VERO DF-E) | GS-DFe 34088530 / 29532391 (VERO DF-E 6811472) | 0,5h |
| 34319588 / 29532369 (Flávia, GS, 30/12 13:00 0,5h - DECOLAR) | GS 34087110 / 29532392 (DECOLAR 6811165) | 0,5h |
| Lucimara (CF) - ALURA: 29532352 (34133952, 07/12 11:30 0,5h), 29532370 (34159347, 09/12 15:30 0,5h) | - | **1h PENDENTE** (07/12 e 09/12 lotados; destino CF 34088638) |
| Flávia 29532377 (Daily, atividade interna 34206296) | - | não espelhado (atividade interna) |
| 34155988 / 29532399 (Flávia, GS, 30/12 13:30 0,5h - CEREAL) | GS 34088685 / 29532890 (CEREAL 6811519) | 0,5h |
| 34320285 / 29532415 (Flávia, GS, 30/12 14:00 0,5h - AVIVA) | GS 34087182 / 29532891 (AVIVA 6811197) | 0,5h |
| 34321099 / 29532628 (Marcelo Garcia, CT, 30/12 10:00 2h - VERO DF-E) | - | **2h PENDENTES** (VERO DF-E sem saldo CT) |
| 34211642 / 29532968 (Gabriela, CF, 30/12 10:30 1,5h - CEREAL) | CF-TAX ONE 34088683 / 29533519 (CEREAL 6811519; deslocado para 14:30) | 1,5h |
| 34319349 / 29532934 (Gabriela, CF, 29/12 13:00 3h - EY) | CF-TAX ONE 34094061 / 29533520 (EY 6812767; deslocado para 09:00) | 3h |
| 34319373 / 29532889 (Gabriela, CF, 22/12 18:00 0,5h - Logicalis) | - | **0,5h PENDENTE** (CF 34088472: "Limite de apontamento por esforço estimado excedido") |
| 34322154 / 29533876 (Gabriela, 04/12 09:00 3h - pasta interna 6835232) | - | não espelhado (atividade interna) |
| 34322154 / 29533884 (Gabriela, 07/12 10:30 1h - pasta interna 6835232) | - | não espelhado (atividade interna) |
| 34133967 / 29534907 (Lucimara, CF, 01/12 09:00 3h - AVIVA; substitui 29529757, excluído pela consultora) | - | **3h PENDENTES** (01/12 lotado no usuário da integração; destino CF-TAX ONE 34087181) |
| 34320308 / 29534774 (Lucimara, 11/12 13:00 2h - FIAP implantação 6863136) | - | não espelhado (pasta fora do escopo) |
| 34322154 / 29534661 (Lucimara, 04/12 09:00 3h - pasta interna 6835232) | - | não espelhado (atividade interna) |
| 34322288 / 29535609 (Gabriela, CF, 29/12 17:00 1h - ENVU) | CF 34115120 / 29535674 (ENVU 6817312; deslocado para 16:00) | 1h |
| 34322288 / 29535610 (Gabriela, CF, 30/12 13:00 2h - ENVU) | CF 34115120 / 29535675 (ENVU 6817312; deslocado para 16:00) | 2h |
| 34322288 / 29535611 (Gabriela, CF, 30/12 15:00 1,5h - ENVU) | CF 34115120 / 29535676 (09:30 1h) | 1h + **0,5h PENDENTE** (30/12 lotado) |
| 34211642 / 29535613 (Gabriela, CF, 30/12 16:30 2,5h - CEREAL) | - | **2,5h PENDENTES** (30/12 lotado no usuário da integração; destino CF-TAX ONE 34088683) |
| 34155988 / 29535627 (Gabriela, CF, 29/12 09:30 0,5h - CEREAL) | CF-TAX ONE 34088683 / 29535677 (CEREAL 6811519; deslocado para 13:30) | 0,5h |
| Marcelo Garcia (CT) - VERO DF-E 34313896: 29537788 (30/12 08:00 2h), 29537790 (30/12 16:00 1h) | - | **3h PENDENTES** (VERO DF-E sem saldo CT) |
| 34155298 / 29539279 (Deocleciano, ABAP, 04/12 08:00 0,5h - Logicalis) | ABAP 34088473 / 29539306 (deslocado para 11:00) | 0,5h |
| 34155298 / 29539291 (Deocleciano, ABAP, 17/12 08:00 0,5h) | ABAP 34088473 / 29539307 (deslocado para 13:30) | 0,5h |
| 34155298 / 29539292 (Deocleciano, ABAP, 18/12 08:00 0,5h) | ABAP 34088473 / 29539308 (deslocado para 09:00) | 0,5h |
| 34155298 / 29539293 (Deocleciano, ABAP, 21/12 08:00 1,5h) | ABAP 34088473 / 29539309 (09:30, 1h; parcial) | 1h (**0,5h PENDENTE**) |
| Deocleciano (ABAP) - Logicalis 34155298: 29539276, 29539277, 29539278 (01-03/12), 29539280, 29539281, 29539282 (07-09/12), 29539283 (11/12), 29539288, 29539289, 29539290 (14-16/12) - 0,5h cada (datas lotadas); 29539294 (22/12 1h), 29539295 (23/12 1h) | - | **7h PENDENTES** (ABAP 34088473 atingiu a estimativa de 4h; total pendente Logicalis ABAP 7,5h) |
| Deocleciano (ABAP) - Loja Elétrica 34133949: 29539259 (04/12 15:00 4h), 29539261 (09/12 14:30 1h) | - | **5h PENDENTES** (Loja Elétrica sem saldo ABAP) |
| 34155988 / 29539317 (Deocleciano, ABAP, 22/12 09:00 3h - CEREAL) | ABAP 34088684 / 29539346 (15:00, 0,5h; parcial) | 0,5h (**2,5h PENDENTES**, 22/12 lotado) |
| 34155988 / 29539318 (Deocleciano, ABAP, 28/12 09:00 3h) | ABAP 34088684 / 29539347 (09:30, 2,5h) + 29539348 (14:00, 0,5h) (dividido por conflito) | 3h |
| Deocleciano (ABAP) - CEREAL 34155988: 29539313 (01/12 2h), 29539314 (03/12 3h), 29539315 (08/12 3h), 29539316 (09/12 3h) | - | **11h PENDENTES** (datas lotadas no usuário da integração; saldo ABAP CEREAL ainda 10,5h livres) |
| Lucimara (CF) - AVIVA 34133970: 29539546 (01/12 10:00 2h) | - | **2h PENDENTES** (01/12 lotado; destino CF-TAX ONE 34087181) |
| Lucimara (CF) - FIAP implantação 6863136 (34320308): 29539558 (11/12 1,5h), 29539560 (11/12 1h) | - | não espelhado (projeto de implantação) |
| Lucimara (CF) - AVIVA 34320285: 29539584 (30/12 13:00 2h) | - | **2h PENDENTES** (30/12 lotado no usuário da integração; destino CF-TAX ONE 34087181) |
| Lucimara (CF) - CAF DFe 6830102 (34155296): 29539575 (03/12 11:00 0,5h) | - | **0,5h PENDENTE** (CAF DFe sem saldo) |

## Histórico de execuções

### Fase de testes (09/11/2026, cliente ARTIA)
- 4 execuções manuais: criação da atividade de teste 34023217, notificação Teams (HTTP 202), recálculo CF→ABAP,
  espelhamento do apontamento 29207528 (3h) na atividade de saldo ABAP. A pasta de teste ARTIA (6797865) não existe mais.

### 02/12/2026 – carga inicial de produção (e-mails de 01–02/12) — manual, **sem notificações Teams**
- 57 e-mails lidos (01/12 00:00 → 02/12 20:13:49Z).
- Criadas 17 atividades:
  - Loja Elétrica, pasta "01 - Dezembro / 26": 34133949 "Relatório de Saldos de Estoques" (CF, 2h; saldo CF 50h → 48h livres).
  - Triagem 6760487 (16): 34133951 Lafaiete (VERO) · 34133952 XML duplicados (ALURA) · 34133953 Dump SAPLSAFE (Logicalis) ·
    34133954 Erro JOB J2R (CEREAL) · 34133959 SAFX52 (CEREAL) · 34133960 Resetar senha (CEREAL) ·
    34133961 Tracker carta de correção (AVIVA) · 34133962 Template energia Sauipe (AVIVA) · 34133963 DIFAL Sauipe (AVIVA) ·
    34133964 REINF PM3 (ALURA) · 34133965 Carga CTRQ GO (AVIVA) · 34133966 Template energia CTRQ (AVIVA) ·
    34133967 Entradas Capere (AVIVA) · 34133968 Carregamento NFs PM3 (ALURA/Hirano) · 34133969 Carga CTRQ SP (AVIVA) ·
    34133970 Carga Sauipe (AVIVA).
- Atualizadas (descrição): 33970122 "Erro job ZSAFE017" (Logicalis) e 33872099 "Apuração retenções - Registro F600" (ALURA).
- Ignoradas (só e-mails internos, sem atividade existente): VSTP código de serviço, Logicalis Criação Usuário Onesource
  (contém credenciais), CAF BRASIL falha processamento, NFe ENERGIA ELETRICA SAUIPE.
- Etapa 3: nenhum apontamento nas atividades da rotina.
- **Último e-mail processado: 2026-12-02T20:13:49Z** (processar a partir deste horário na próxima execução).

### 02/12/2026 19:06 (BRT) – execução agendada
- 1 e-mail: resposta em "URGENTE: TEMPLATE ENERGIA CTRQ MATRIZ GO" → descrição da 34133966 atualizada (sem Teams). Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-02T21:04:37Z**
- 02/12/2026 20:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 02/12/2026 21:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 02/12/2026 22:06 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 02/12/2026 23:06 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 03/12/2026 00:06 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 03/12/2026 01:06 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 03/12/2026 02:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 03/12/2026 03:06 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 03/12/2026 04:06 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 03/12/2026 05:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 03/12/2026 06:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 03/12/2026 07:06 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 03/12/2026 08:06 (BRT): sem e-mails novos (conferido: mais recente da caixa ainda é 2026-12-02T21:04:37Z); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.
- 03/12/2026 09:06 (BRT): sem e-mails novos (conferido: mais recente da caixa ainda é 2026-12-02T21:04:37Z); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-02T21:04:37Z.

### 03/12/2026 10:05 (BRT) – execução agendada
- 3 e-mails novos (09:38–09:46):
  - "Usuário Bloqueado" (Fernando Medeiros, Loja Elétrica) → criada **34135513** na pasta "01 - Dezembro / 26" (CF, 2h;
    saldo CF 50h − 0h real − 2h reserva da 34133949 = 48h → estimativa 2h; agora 46h livres). Teams enviado (HTTP 202).
  - "RES: RITM0254678 - SPED ECD 2025 - TAX ONE" (Felipe Ueda, Logicalis; sem atividade existente) → criada **34135514**
    na triagem (2 contratos), com resumo do histórico da conversa desde 05/11. Teams enviado (HTTP 202).
  - "Logicalis Criacao Usuario Onesource REINF" (só e-mail interno J2R, contém credenciais) → ignorado.
- Etapa 2: sem outras alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-03T12:46:40Z**

### 03/12/2026 11:06 (BRT) – execução agendada
- 2 e-mails novos:
  - "São Paulo (IBGE 3550308) - Erro 637 para tomador estrangeiro nas lojas" (Andrés González, despegar.com — domínio
    ainda não mapeado) → criada **34136625** na triagem. Teams enviado (HTTP 202).
  - "RES: Usuário Bloqueado" (resposta do Suporte J2R) → descrição da 34135513 atualizada (sem Teams).
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- Método: listar os e-mails mais recentes da caixa (ordem decrescente) e comparar com o último processado
  (confere também o total da caixa).
- **Último e-mail processado: 2026-12-03T13:54:15Z**

### 03/12/2026 12:05 (BRT) – execução agendada
- 2 e-mails novos (respostas em conversas existentes, sem Teams):
  - "RE: Usuário Bloqueado" (Gabriela Lino: usuário ativado no Taxone Produção) → descrição da 34135513 atualizada.
  - "RE: Erro JOB J2R" (Deocleciano Neto: causa no gerenciamento de logs SAP; pede abertura de chamado na TR) →
    descrição da 34133954 atualizada.
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-03T14:50:11Z**

### 03/12/2026 13:06 (BRT) – execução agendada
- 1 e-mail: "RES: Usuário Bloqueado" (Fernando Medeiros confirma que funcionou) → descrição da 34135513 atualizada (sem Teams).
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-03T16:02:25Z**
- 03/12/2026 14:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T16:02:25Z.
- 03/12/2026 15:05 (BRT): 4 e-mails novos.
  - Criadas na triagem (com notificação Teams HTTP 202): 34138203 "Avaliação de impacto das novas tags da NT 2026.008 no DFE"
    (SKY - Lucas Augusto Rehder De Oliveira; cliente não mapeado, incluído na tabela como "a confirmar") e 34138204
    "REGISTRO K290, K291 E K292" (CEREAL - Patricia Wohnrath de Moraes; conversa iniciada em nov/26, só e-mail J2R no
    período, mas com e-mails da cliente no encadeamento → histórico anterior resumido na descrição).
  - Atualizada: 34133954 "Erro JOB J2R" (Gabriela: ticket #210919 aberto na Thomson Reuters).
  - Sem alterações de estimativa; nenhum apontamento.
  - **Último e-mail processado: 2026-12-03T18:02:57Z**
- 03/12/2026 16:05 (BRT): 3 e-mails novos, só atualizações (sem notificação Teams).
  - 34138203 "Avaliação de impacto das novas tags da NT 2026.008 no DFE" (SKY): Ricardo Sardinha pede urgência
    (cenário crítico) e Lucas envia convite de reunião Teams a Carlos Lista (link/senha omitidos por conter credencial).
  - 34133949 "Relatório de Saldos de Estoques" (Loja Elétrica): Flávia pede documentação da rotina da consultoria anterior.
  - Sem alterações de estimativa; nenhum apontamento.
  - **Último e-mail processado: 2026-12-03T18:51:33Z**
- 03/12/2026 17:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T18:51:33Z.
- 03/12/2026 18:05 (BRT): 1 e-mail novo, só atualização (sem notificação Teams).
  - 34133968 "Dúvida sobre carregamento de notas fiscais de compra - PM3" (ALURA/Hirano; atividade já movida para a pasta
    "12- Dezembro / 27"): Lucimara informa que as NFs estão no Tracker Center, algumas com status de canceladas.
  - Sem alterações de estimativa; nenhum apontamento.
  - **Último e-mail processado: 2026-12-03T20:43:09Z**
- 03/12/2026 19:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 03/12/2026 20:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 03/12/2026 21:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 03/12/2026 22:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 03/12/2026 23:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 04/12/2026 00:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 04/12/2026 01:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 04/12/2026 02:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 04/12/2026 03:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 04/12/2026 04:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 04/12/2026 05:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 04/12/2026 06:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 04/12/2026 07:05 (BRT): sem e-mails novos; sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.
- 04/12/2026 08:05 (BRT): sem e-mails novos (total da caixa inalterado: 4749); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-03T20:43:09Z.

### 04/12/2026 09:05 (BRT) – execução agendada
- 1 e-mail: "RES: Urgente: Problemas de rejeição de IE" (Isabela/CAF, 09:04) – erro de IE no DFE voltou a ocorrer (CAF BRESSER). CAF sem pasta do mês → criada **34142202** na triagem, com resumo do histórico de 16-17/11. Teams: "aguardando triagem" (202).
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-04T12:04:47Z**

### 04/12/2026 10:05 (BRT) – execução agendada
- 3 e-mails, todos em conversas existentes (sem Teams): Flávia (09:19) em 34142202 "Urgente: Problemas de rejeição de IE" (CAF); Rodrigo Teixeira (09:51, cobra docs da antiga consultoria) em 34133949 "Relatório de Saldos de Estoques" (Loja Elétrica); Carlos Lista (09:54, aceita reunião) em 34138203 NT 2026.008 (SKY).
- Observado: 34138203 foi movida manualmente para o projeto "PS_064_2026 - SKY - SUPORTE DF-E SAAS" (6807850); tabela de mapeamento atualizada.
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-04T12:54:33Z**

### 04/12/2026 11:06 (BRT) – execução agendada
- 1 e-mail: "Carregamento template FromTo" (Martina Kohl/Hirano → ALURA, 10:36) – dificuldade na carga de tabelas via template no novo layout do FromTo. ALURA sem pasta Dez/26 → criada **34143275** na triagem. Teams: "aguardando triagem" (202).
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-04T13:36:40Z**
- 04/12/2026 12:05 (BRT): sem e-mails novos (total da caixa inalterado: 4754); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-04T13:36:40Z.
- 04/12/2026 13:06 (BRT): sem e-mails novos (total da caixa inalterado: 4754); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-04T13:36:40Z.

### 04/12/2026 14:05 (BRT) – execução agendada
- 3 e-mails em conversas existentes (sem Teams): Suporte J2R (13:51) e Lucimara (14:01, pede o template usado) em 34143275 "Carregamento template FromTo" (ALURA); Isabela/CAF (14:04, "Algum retorno?") em 34142202 "Urgente: Problemas de rejeição de IE" – cliente cobrando, ainda na triagem.
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-04T17:05:18Z**

### 04/12/2026 15:05 (BRT) – execução agendada
- 3 e-mails em conversas existentes (sem Teams): Martina (14:23) e Lucimara (15:02) em 34143275 "Carregamento template FromTo" – dúvida resolvida (Ações em Massa >> Executar), Lucimara ofereceu reunião; Suporte J2R (14:53, "ainda em análise") em 34142202 "Urgente: Problemas de rejeição de IE" (CAF).
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-04T18:02:37Z**

### 04/12/2026 16:05 (BRT) – execução agendada
- 1 e-mail: Welder (15:28) em 34142202 "Urgente: Problemas de rejeição de IE" (CAF) – filial com bloqueio por consumo indevido; orientado não emitir por 1h; nota em processamento. Sem Teams.
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-04T18:28:34Z**

### 04/12/2026 17:05 (BRT) – execução agendada
- 1 e-mail: Gabriela Lino (16:44) em 34133949 "Relatório de Saldos de Estoques" (Loja Elétrica) – análise preliminar + orientação de relatório de inventário filtrável por Natureza de Estoque (ST/HI), com PDF e modelo anexos; oferece reunião. Sem Teams.
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-04T19:45:05Z**

### 04/12/2026 18:05 (BRT) – execução agendada
- 1 e-mail: Fabiana Giupato/CTRENS (17:44) em 34142202 "Urgente: Problemas de rejeição de IE" (CAF) – também afetada pela restrição; não conseguiu cancelar a NF 5247 hoje. Sem Teams.
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-04T20:45:02Z**
- 04/12/2026 19:06 (BRT): sem e-mails novos (total da caixa inalterado: 4763); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-04T20:45:02Z.
- 04/12/2026 20:05 (BRT): sem e-mails novos (total da caixa inalterado: 4763); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-04T20:45:02Z.
- 04/12/2026 21:05 (BRT): sem e-mails novos (total da caixa inalterado: 4763); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-04T20:45:02Z.
- 04/12/2026 22:05 (BRT): sem e-mails novos (total da caixa inalterado: 4763); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-04T20:45:02Z.
- 04/12/2026 23:05 (BRT): sem e-mails novos (total da caixa inalterado: 4763); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-04T20:45:02Z.
- 07/12/2026 00:05 (BRT): 1 e-mail novo (06/12 10:05, Marketing J2R "Parabéns, Marcelo Pegoraro Garcia!" para todos@) — comunicado interno, ignorado; sem alterações de estimativa; nenhum apontamento. **Último e-mail processado: 2026-12-06T13:05:26Z**
- 07/12/2026 01:05 (BRT): sem e-mails novos (total da caixa inalterado: 4764); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-06T13:05:26Z.
- 07/12/2026 02:05 (BRT): sem e-mails novos (total da caixa inalterado: 4764); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-06T13:05:26Z.
- 07/12/2026 03:05 (BRT): sem e-mails novos (total da caixa inalterado: 4764); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-06T13:05:26Z.
- 07/12/2026 04:05 (BRT): sem e-mails novos (total da caixa inalterado: 4764); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-06T13:05:26Z.
- 07/12/2026 05:05 (BRT): sem e-mails novos (total da caixa inalterado: 4764); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-06T13:05:26Z.
- 07/12/2026 06:05 (BRT): sem e-mails novos (total da caixa inalterado: 4764); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-06T13:05:26Z.
- 07/12/2026 07:05 (BRT): sem e-mails novos (total da caixa inalterado: 4764); sem alterações de estimativa; nenhum apontamento. Último e-mail processado permanece 2026-12-06T13:05:26Z.

### 07/12/2026 08:20 (BRT) – decisões do usuário
- SKY: novos chamados continuam indo para a **triagem**.
- Despegar/Decolar: cliente DECOLAR, contrato "PS_073_2026 - DECOLAR - SUPORTE DFe Saas_maio_26 à abril_27" (6807833); pasta Dez/26 = 6811165. Novos chamados passam a ir para a pasta do mês.
- A atividade 34136625 (Erro 637, Despegar, criada em 03/12) continua na triagem; não foi movida.

### 07/12/2026 08:05 (BRT) – execução agendada
- 1 e-mail novo, em conversa existente (sem Teams): Isabela Novaes Vieira (CAF, 08:04) informa que o erro de IE voltou a ocorrer nas emissões para a filial Bresser (agradece a NF 5250) → descrição da 34142202 "Urgente: Problemas de rejeição de IE" atualizada (segue na triagem).
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-07T11:04:33Z**

### 07/12/2026 09:05 (BRT) – execução agendada
- 2 e-mails novos, em conversa existente (sem Teams): Flávia Rossi (08:20, para Fabiana — seguirão com causa raiz e cancelamento da NF; 08:21, para Isabela — seguem na análise) → descrição da 34142202 "Urgente: Problemas de rejeição de IE" atualizada (segue na triagem).
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-07T11:21:48Z**

### 07/12/2026 10:05 (BRT) – execução agendada
- 5 e-mails novos:
  - "946 - Rejeição: Informado código de benefício fiscal incorreto ou inexistente na UF [nItem: 1]" (Fabiana Giupato, CTRENS, 09:44 — CBENEF SP04999/CST 41 da NF 5247) → criada **34149813** na triagem (ctrens tratado como CAF). Teams enviado (HTTP 202).
  - "NF DEVOLUÇÃO ICMS DESONERADO CTRQ" (Luana Urzeda, AVIVA, 09:43 + reenvio 09:44) → criada **34149814** na triagem (2 contratos). Teams enviado (HTTP 202).
  - Isabela (CAF, 09:51 — 4 notas paradas na filial HTL e 1 na CGC, todas com rejeição de IE) → descrição da 34142202 atualizada.
  - Suporte J2R (09:49, "em análise") → descrição da 34133952 "Arquivos XML duplicados…" (ALURA) atualizada; observado que foi movida manualmente para a pasta "01- Dezembro / 26" (6811505).
- Etapa 2: sem alterações (atividades novas na triagem, sem estimativa). Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-07T12:51:00Z**

### 07/12/2026 11:06 (BRT) – execução agendada
- 5 e-mails novos:
  - "TEMPLATE F100/F120 EFD CONTRIBUIÇÕES SAUIPE" (Luana Urzeda, AVIVA, 10:09, prioridade alta — carga no Tax One da competência 10/2026, prazo EFD 10º dia útil) → criada **34150313** na triagem (2 contratos). Teams enviado (HTTP 202).
  - Suporte J2R (10:30, CBenef SP099999 para CST 41/CFOP 5927, NF aprovada) e Fabiana (10:53, agradece) → descrição da 34149813 "946 - Rejeição…" atualizada (questão aparentemente resolvida).
  - Suporte J2R (10:37, verificarão após regularização do ambiente de Produção) → descrição da 34142202 "Urgente: Problemas de rejeição de IE" atualizada.
  - "ENC: Referência literária - Palestra Eduardo sobre Liderança." (Érica Santos para todos@) → comunicado interno, ignorado.
- Etapa 2: sem alterações. Etapa 3: nenhum apontamento.
- **Último e-mail processado: 2026-12-07T13:53:54Z**

### 07/12/2026 12:06 (BRT) – execução agendada
- 5 e-mails novos, nenhuma atividade criada (sem Teams).
- 34143275 "Carregamento template FromTo" (ALURA/Hirano, triagem, status "Atendido (Aguardando validação)"): acrescentados Martina 11:17 (novo erro, prints), Lucimara 11:47 e 11:57 (pediu os arquivos), Martina 12:01 (enviou 2 arquivos). Chamado reaberto na prática; status não alterado pela rotina.
- 34136625 Despegar Erro 637: acrescentada cobrança do Andrés (11:39). A atividade já está na pasta "08- Dezembro / 26" do contrato DECOLAR (movida manualmente); pasta mantida.
- Etapa 3: sem novos apontamentos.
- **Último e-mail processado: 2026-12-07T15:01:19Z**

### 07/12/2026 13:06 (BRT) – execução agendada
- 1 e-mail novo: Martina 12:08 acrescentada em 34143275 (FromTo Hirano): erro ocorre também fora de template, "é erro de login e não de arquivo". Sem criações, sem Teams; Etapa 3 sem novos apontamentos.
- **Último e-mail processado: 2026-12-07T15:08:45Z**

### 07/12/2026 14:06 (BRT) – execução agendada
- 5 e-mails novos:
  - "TEMPLATE F100/F120 CTRQ MATRIZ COMPETENCIA 10/2026" (Luana Urzeda, AVIVA, 13:22, prioridade alta) + respostas da Lucimara 13:47/13:50 (duplicada) → criada **34151089** na triagem (2 contratos). Teams enviado (HTTP 202).
  - Rodrigo Teixeira (13:57) em 34133949 "Relatório de Saldos de Estoques" (Loja Elétrica): filtro sugerido não atende sem exceção para ST; pede reunião.
  - Roger Munhoz (14:03) em 34143275 "Carregamento template FromTo" (Hirano): senha de conexão com o Tax One estava vencida; pede novo teste.
- Etapa 3: sem novos apontamentos.
- **Último e-mail processado: 2026-12-07T17:03:55Z**

### 07/12/2026 15:06 (BRT) – execução agendada
- 6 e-mails novos, nenhuma criação (sem Teams):
  - 34142202 "Urgente: Problemas de rejeição de IE" (CAF): Suporte 14:29 (notas Bresser aprovadas manualmente incluindo a tag IE no bloco Entrega; Sefaz passou a validar — cliente deve corrigir na origem), Flávia 14:35 (mesma ação para Guido Caloi, aprovadas), Isabela 14:40 e 14:42 (vão verificar adequação com a TI).
  - 34143275 "Carregamento template FromTo" (Hirano): Martina 14:15 "Deu certo" (resolvido após renovar a senha de conexão).
  - "Logicalis - Cronograma - Agendamento de Jobs OBTI /MSAFX/" (Deocleciano, 14:57): só e-mail interno J2R nesta execução e sem atividade existente (conversa iniciada em nov/26) → ignorado.
- Etapa 3: sem novos apontamentos.
- **Último e-mail processado: 2026-12-07T17:57:32Z**

### 07/12/2026 16:05 (BRT) – execução agendada
- 1 e-mail: Roger Munhoz (15:22) em 34149814 "NF DEVOLUÇÃO ICMS DESONERADO CTRQ" (AVIVA) – cenário novo, encaminhado à fábrica de software. Sem criações/Teams; Etapa 3 sem novos apontamentos.
- **Último e-mail processado: 2026-12-07T18:22:12Z**

### 07/12/2026 17:05 (BRT) – execução agendada
- 1 e-mail: "Password reset request" (Thomson Reuters, 17:04) – notificação de senha → ignorado (não copiar credenciais).
- Triagem manual da Flávia: atividades AVIVA movidas para a pasta "12- Dezembro / 26" do contrato BPO CARGAS (6811197), inclusive 34149814 (tipo Desenvolvimento, 5h, resp. Roger), 34150313 e 34151089 (sem tipo e sem estimativa).
- **Etapa 3 (primeiro espelho de produção):** apontamento 29411828 (Lucimara/equipe Consultor Funcional, 1h, 03/12 16:00) em 34133963 "DIFAL SAUIPE NF ENTRADA" → espelhado em CF-TAX ONE 34087181 (apontamento 29412645).
- Etapa 2 (CF, contrato AVIVA BPO): 44h − 1h real − 19h reservadas (34133962/65/66/67/69/70 = 3h cada; 34133963 = 2h − 1h) = **24h livres**. Estimativas manuais preservadas.
  Pendências (não alteradas pela rotina): 34133961 é CT (2h) e 34149814 é Desenvolvimento (5h), mas a pasta não tem atividade de saldo desses cargos; 34150313/34151089 estão sem tipo/estimativa.
- **Último e-mail processado: 2026-12-07T20:04:09Z**

### 07/12/2026 18:05 (BRT) – execução agendada
- 1 e-mail: Lucimara (17:42) em 34133952 "Arquivos XML duplicados…" (ALURA, pasta 6811505): não existem mais duplicidades.
- Triagem manual: 34142202 (IE, CAF) e 34149813 (CBenef, CTRENS) movidas para a pasta "01- Dezembro / 26" do contrato CAF (6822823) — confirma na prática CTRENS = CAF.
- **Etapa 3:** apontamento 29412899 (Flávia, equipe Gerente Suporte, 1h, 07/12 09:30) em 34149813 → espelhado em GS 34145436 (apontamento 29413655).
- Etapa 2 (CAF): CF 5h − 0 real − reservas (34142202 = 4h; 34149813 = 2h − 1h) = **0h** → novas atividades CF da CAF ficarão sem estimativa + aviso "sem saldo". GS 5h − 1h = 4h.
- **Último e-mail processado: 2026-12-07T20:42:39Z**

### 07/12/2026 19:05 (BRT) – execução agendada
- 1 e-mail: Lucimara (19:01) em 34150313 "TEMPLATE F100/F120 EFD CONTRIBUIÇÕES SAUIPE" (AVIVA): carga F100/F120 10/2026 concluída, evidências enviadas para validação. Sem criações/Teams.
- Triagem manual: 34150313 e 34151089 classificadas como CF com 3h cada (pendência de tipo/estimativa resolvida).
- Etapa 2 (CF, AVIVA BPO): 44h − 1h real − 25h reservadas (6×3h + 34133963 1h restante + 2×3h F100/F120) = **18h livres**.
- Etapa 3: sem novos apontamentos.
- **Último e-mail processado: 2026-12-07T22:01:09Z**

### 07/12/2026 20:05 (BRT) – execução agendada
- Sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-07T22:01:09Z**
- 07/12/2026 21:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-07T22:01:09Z**
- 07/12/2026 22:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-07T22:01:09Z**
- 07/12/2026 23:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-07T22:01:09Z**

### 08/12/2026 00:05 (BRT) – execução agendada
- Sem e-mails novos.
- Etapa 3: 2 apontamentos novos de **Welder Figueiredo (312579)**, que não pertence a nenhuma equipe → **não espelhados** (cargo indefinido), pendente de definição:
  - 29414614 (07/12 13:00, 3h) em 34133951 "URGENTE - Falha na integração com a Prefeitura de Conselheiro Lafaiete/MG" (VERO, agora na pasta "12- Março / 27" do contrato PS_122_2025 VERO DF-E, 6811475; CF, 6h);
  - 29414616 (07/12 16:00, 2h) em 34142202 "Urgente: Problemas de rejeição de IE" (CAF, 6822823; CF, 4h).
- Etapa 2: VERO DF-E (pasta 6811475): CF-DFe 34088535 48h − 0 espelhado − 6h reserva (34133951) = 42h livres; GS-DFe 34088536 12h. CAF CF segue 0h livre (sem espelho, reserva da 34142202 continua 4h).
- **Último e-mail processado: 2026-12-07T22:01:09Z**
- 08/12/2026 01:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes de espelho). **Último e-mail processado: 2026-12-07T22:01:09Z**
- 08/12/2026 02:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-07T22:01:09Z**
- 08/12/2026 03:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-07T22:01:09Z**
- 08/12/2026 04:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-07T22:01:09Z**
- 08/12/2026 05:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-07T22:01:09Z**
- 08/12/2026 06:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-07T22:01:09Z**
- 08/12/2026 07:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-07T22:01:09Z**

### 08/12/2026 08:05 (BRT) – execução agendada
- 3 e-mails novos, 3 atividades criadas (Teams enviado, HTTP 202 nos 3):
  - "Solicitação de apoio durante análise do sistema pelo TI" (Isabela/CAF, 07:57 — aprovar NF 34222 enquanto o TI ajusta o sistema) → criada **34153597** na pasta "01- Dezembro / 26" da CAF (6822823), tipo CF, relacionada à 34142202. **Saldo CF = 0h** → sem estimativa + comentário "sem saldo" + aviso no Teams.
  - "ENC: INC16260991_CHG0731843_BR_MST/AMS Z_FI_GL_TAXONE_BR_MTH2- Job cancelled in system due to file path issue" (encaminhado por Flávia, 07:25; conversa da EY Mercury AMS com Alberto Conte, 04/12) → criada **34153598** na triagem (EY, vários contratos).
  - "ENC: TaxOne - Test SE4" (encaminhado por Flávia, 07:25; ata EY de 25/11 + Alberto/Naresh/Deocleciano 04/12; link/senha de reunião omitidos) → criada **34153599** na triagem (EY).
- Mapeamento: domínios EY incluídos (vários contratos → triagem).
- Etapa 2: CAF CF 5h − 0 espelhado − reservas (34142202 4h; 34149813 1h) = 0h. Etapa 3: sem novos apontamentos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-08T10:57:51Z**
- 08/12/2026 09:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-08T10:57:51Z**

### 08/12/2026 10:05 (BRT)
- Etapa 1: 4 e-mails novos (encaminhamentos da Flávia de 2 conversas ENVU/EY). ENVU tem 2 contratos → triagem:
  34154082 "ENVU - Serviços - Análise TaxOne 2ºQ | Ajustes 11/2026" (solicitante Eloisa Pereira/EY) e
  34154083 "Envu- Relatorios Fechamento 11.2026" (solicitante Daniela Alves/ENVU). Mapeamento envu.com incluído.
- Teams: 2 cards "Ticket aguardando triagem" (HTTP 202).
- Constatado: CEREAL agora tem pasta Dez/26 (6811519) com saldos CF-TAX ONE 80h, ABAP 16h, GS 16h; as atividades CEREAL foram movidas para lá.
- Etapa 3: 2 apontamentos da Gabriela (equipe CF, 1h cada, 02/12) em 34133960 "RESETAR SENHA - TAX ONE" → espelhados em CF-TAX ONE 34088683 (29416562, 29416564).
- Etapa 2: CEREAL CF-TAX ONE 80h − 2h espelhadas = 78h livres. Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-08T12:38:32Z**

### 08/12/2026 11:05 (BRT)
- Etapa 1: 3 e-mails novos.
  - AVIVA "NF DEVOLUÇÃO ICMS DESONERADO CTRQ" (34149814, pasta AVIVA Dez/26): acrescentados Roger 08/12 10:14 (nova implementação com coluna cBenef) e Luana 10:18 (vai validar).
  - SKY "Atualização do DFE": criada 34154839 na triagem (Lucas Oliveira pede nova data para atualizar o conector DFe; dados de acesso da reunião Teams não copiados).
- Teams: 1 card "Ticket aguardando triagem" (HTTP 202).
- Etapa 3: apontamento 29416974 (Gabriela, CF, 0,5h) em 34138204 "REGISTRO K290, K291 E K292" → espelhado em CF-TAX ONE CEREAL 34088683 (29417149).
- Etapa 2: CEREAL CF-TAX ONE 80h − 2,5h espelhadas = 77,5h livres. Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-08T13:49:58Z**

### 08/12/2026 12:05 (BRT)
- Etapa 1: 2 e-mails novos, ambos de conversas já existentes (sem criação, sem Teams):
  - CAF "Solicitação de apoio durante análise do sistema pelo TI" (34153597): Flávia 11:37 — notas 34222, 256 e 7085 aprovadas; proposta do Roger de rotina de tratamento pré-DFe, estimativa 3 a 5h, aguardando aprovação da CAF (CAF CF segue sem saldo).
  - Loja Elétrica "Relatório de Saldos de Estoques" (34133949): Gabriela 11:45 propõe reunião em 09/12 às 14:00.
- Etapa 2/3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-08T14:45:15Z**

### 08/12/2026 13:05 (BRT)
- Etapa 1: 8 e-mails novos (encaminhamentos de conversas antigas + SKY).
  - Criadas no contrato: 34155296 "CAF BRASIL - Falha no processamento dos arquivos no TaxOne - Outubro/2023" (CAF Dez/26, CF, **sem saldo**) e 34155297 "VSTP - código de serviço" (ALURA Dez/26 6811505, CF, 1h).
  - Criadas na triagem: 34155298 "Logicalis - Cronograma - Agendamento de Jobs OBTI /MSAFX/" e 34155299 "Carga SAFX01 Tax One - Outubro/26" (EY).
  - SKY 34154839 "Atualização do DFE": acrescentados 3 e-mails (Carlos Lista e Lucas combinam 08/12 às 15:00).
- Teams: 5 cards (2 criadas no contrato, 1 sem saldo CAF, 2 triagem) — HTTP 202.
- Constatado: ALURA agora tem pasta Dez/26 (6811505) com saldos CF 24h, CT 8h, GS 6h.
- Etapa 2: ALURA CF 24h − estimativas 10h = 14h livres; CAF CF 0h. Etapa 3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-08T15:40:06Z**

### 08/12/2026 14:05 (BRT)
- Etapa 1: 3 e-mails novos, todos de conversas existentes (sem criação, sem Teams):
  - CAF "Solicitação de apoio durante análise do sistema pelo TI" (34153597): Isabela 13:11 pede aprovação das NF 257 (CGC) e 7087 (CO); Flávia 13:42 — notas aprovadas.
  - SKY "Atualização do DFE" (34154839): Lucas 14:02 pergunta se podem entrar já às 14h.
- Etapa 2/3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-08T17:03:11Z**

### 08/12/2026 15:05 (BRT)
- Etapa 1: 3 e-mails novos.
  - CEREAL "PROBLEMAS R-2010 (04/2026)": sem atividade existente → criada 34155988 na pasta CEREAL Dez/26 (6811519), CF, solicitante Patricia Wohnrath de Moraes (ajustes da request DS4K903970 trazendo informações indevidas/incompletas; anexos INSS SAP.xlsx e TAX ONE.pdf).
  - AVIVA "TEMPLATE F100/F120 CTRQ MATRIZ COMPETENCIA 10/2026" (34151089): acrescentados Luana 14:58 (envia F120 conforme alinhamento) e Lucimara 15:04 (agradece).
- Teams: 1 card "Atividade criada no contrato" (CEREAL) — HTTP 202.
- Etapa 2: CEREAL CF-TAX ONE 80h − 2,5h espelhadas = 77,5h livres (nova atividade sem estimativa). Etapa 3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-08T18:04:33Z**

### 08/12/2026 16:05 (BRT)
- Etapa 1: 2 e-mails novos na conversa CAF "Solicitação de apoio durante análise do sistema pelo TI" (34153597), sem criação nem Teams: Isabela 15:32 pede aprovação da nota 258; Fernando Posso 15:40 não vê problema em deixar o serviço rodando no servidor e consulta o Kleber.
- Etapa 2/3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-08T18:40:18Z**

### 08/12/2026 17:05 (BRT)
- Etapa 1: 6 e-mails novos.
  - CAF "Solicitação de apoio durante análise do sistema pelo TI" (34153597): Suporte 16:19 — NF 258 aprovada; Isabela 16:28 agradece.
  - VERO/Sigamat "Erro comunicação DFE homologação x Protheus": criada 34156730 na triagem (VERO tem 2 contratos). Cristiano (Sigamat) relata erro de conexão na API da base de homologação do DFe; **usuário/senha do e-mail não copiados**. Mapeamento: sigamat.com.br → VERO.
  - ALURA "VSTP - DUVIDA INSS": criada 34156731 na pasta ALURA Dez/26 (6811505), CF, estimativa 2h, solicitante Rafael Sousa Gomes (Lucimara agendou reunião às 17h).
- Teams: 2 cards (ALURA criada no contrato; VERO triagem) — HTTP 202.
- Etapa 2: ALURA CF 24h − estimativas 12h = 12h livres. Etapa 3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-08T19:48:19Z**

### 08/12/2026 18:05 (BRT)
- Etapa 1: 3 e-mails novos.
  - AVIVA "ACESSO EMISSÃO DE NF TRACKER USUARIO" (Luana, prioridade alta): criada 34157204 na triagem (2 contratos) — acesso ao Tracker para a nova integrante Maria de Sousa Alves.
  - VERO/Sigamat "Erro comunicação DFE homologação x Protheus" (34156730): Suporte 17:22 criou nova chave de acesso (**chave não copiada**). Constatado: atividade já triada pela Flávia e movida para VERO DF-E "09- Dezembro / 26" (6811472), estimativa 2h, resp. Roger, status Atendido.
  - ALURA "VSTP - DUVIDA INSS" (34156731): Lucimara 17:31 enviou o relatório gerado na reunião.
- Teams: 1 card "Chamado aguardando triagem" (AVIVA) — HTTP 202.
- Etapa 2/3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-08T20:32:00Z**

### 08/12/2026 19:05 (BRT)
- Etapa 1: 1 e-mail novo na conversa AVIVA "TEMPLATE F100/F120 CTRQ MATRIZ COMPETENCIA 10/2026" (34151089): Lucimara 18:10 — carga F100/F120 CTRQ 10/2026 concluída no Tax One, evidências enviadas para validação. Sem criação, sem Teams.
- Etapa 2/3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-08T21:11:00Z**
- 08/12/2026 20:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-08T21:11:00Z**
- 08/12/2026 21:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-08T21:11:00Z**
- 08/12/2026 22:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-08T21:11:00Z**

### 08/12/2026 23:05 (BRT)
- Etapa 1: 1 e-mail novo na conversa VERO/Sigamat "Erro comunicação DFE homologação x Protheus" (34156730): Fabio Moura 22:28 confirma que funcionou com a nova chave. Sem criação, sem Teams.
- Etapa 2/3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-09T01:28:22Z**
- 09/12/2026 00:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-09T01:28:22Z**
- 09/12/2026 01:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-09T01:28:22Z**
- 09/12/2026 02:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-09T01:28:22Z**
- 09/12/2026 03:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-09T01:28:22Z**
- 09/12/2026 04:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-09T01:28:22Z**
- 09/12/2026 05:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-09T01:28:22Z**
- 09/12/2026 06:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-09T01:28:22Z**
- 09/12/2026 07:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-09T01:28:22Z**
- 09/12/2026 08:05 (BRT): sem e-mails novos nem apontamentos novos; Welder segue sem equipe. **Último e-mail processado: 2026-12-09T01:28:22Z**

### 09/12/2026 09:05 (BRT)
- Etapa 1: 2 e-mails novos, ambos em conversas com atividade existente (sem criação, sem Teams):
  - CAF "Solicitação de apoio durante análise do sistema pelo TI" (34153597): Isabela 08:47 informa que todas as notas emitidas hoje travaram e pede aprovação das NF 7090 e 7089 (BRESSER), 5271 (HTL) e 259 (CGC). CAF CF segue sem saldo.
  - VERO/Sigamat "Erro comunicação DFE homologação x Protheus" (34156730, VERO DF-E 6811472): Flávia 08:06 agradece o retorno do Fábio.
- Etapa 2/3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-09T11:48:14Z**

### 09/12/2026 10:05 (BRT)
- Etapa 1: 3 e-mails novos.
  - ALURA/Hirano "Erro FromTo": sem atividade existente → criada **34159347** na pasta ALURA Dez/26 (6811505), CF, estimativa 2h, solicitante martina.kohl (erro ao carregar as tabelas 30, 31 e 32 da AOVS; prints no e-mail).
  - CAF "Solicitação de apoio durante análise do sistema pelo TI" (34153597): Suporte 09:27 — NF 7090, 7089 e 259 aprovadas; nota para MECPRO 3D com indIEDest 9 (não contribuinte) e IE ativa, pediu validação à Isabela.
  - CEREAL "PROBLEMAS R-2010 (04/2026)" (34155988): Flávia 09:30 — solicitação em análise.
- Teams: 1 card "Atividade criada no contrato" (ALURA) — HTTP 202.
- Etapa 2: ALURA CF 24h − estimativas 14h = 10h livres. Etapa 3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-09T12:35:43Z**

### 09/12/2026 11:05 (BRT)
- Etapa 1: 8 e-mails novos em 5 conversas.
  - Progresso Copiadoras "[Progresso] TAX ANALYSER - Treinamento" (cliente sem contrato mapeado): sem atividade existente → criada **34159985** na triagem (6760487), sem estimativa, solicitante Mateus Miranda Vieira (pede chave de API do Tax Analyser para consumir dados; Flávia vai verificar com os analistas).
  - ALURA/Hirano "Erro FromTo" (34159347): Suporte 10:33 pede o CSV; Martina 10:50 — as tabelas são carregadas pelo tracker, não por CSV; Suporte 11:05 incluiu Lucimara e Roger.
  - ALURA/FIAP "REINF - PM3 Erro transmissão" (34133964, ALURA Dez/26, estimativa 4h definida manualmente): Lucimara 10:44 — Thomson orientou retransmitir o evento do fornecedor; reenvio rejeitado por já ter sido enviado; pergunta à Késia se já enviou pelo e-CAC.
  - CEREAL "PROBLEMAS R-2010 (04/2026)" (34155988): Patricia 10:12 pede ajuste até amanhã (10/12), senão fará ajuste manual.
  - Loja Elétrica "Relatório de Saldos de Estoques" (34133949): Rodrigo 10:04 confirma reunião hoje 09/12 às 14h e pede o convite.
- Teams: 1 card "Aguardando triagem" (Progresso) — HTTP 202.
- Etapa 2: sem mudança de estimativas (ALURA CF 10h livres). Etapa 3: sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-09T14:05:29Z**

### 09/12/2026 12:05 (BRT)
- Etapa 1: 4 e-mails novos.
  - ALURA/Hirano "Erro FromTo" (34159347): Lucimara 11:11 e 11:17 convida a Martina para conversa no Teams (**link não copiado**); Roger 11:49 — NFS-e 987275 / RPS 797572 sem CPF/CNPJ nem nome do cliente no Tracker Center; propõe cliente genérico (999999 "CLIENTE") no FromTo e aguarda o ok.
  - Sonaca "Obrigações acessórias - Encerramento do ano" (sonaca-es.com): só e-mail da J2R (Lucimara 11:40 enviando relação de atividades/prazos antes das férias coletivas da Sonaca) → **não criada** (sem e-mail do cliente; domínio sem mapeamento — se o cliente responder, vai para a triagem).
- Etapa 2/3: sem mudança de estimativas; sem apontamentos novos; Welder segue sem equipe (2 apontamentos pendentes).
- **Último e-mail processado: 2026-12-09T14:49:56Z**

### 09/12/2026 13:05 (BRT)
- Etapa 1: 4 e-mails novos (todos de consultores J2R).
  - ENVU "Envu- Relatorios Fechamento 11.2026" (34154083): Gabriela 12:11 — NF 1134 reprocessada (relatórios antes/depois anexos); NF 6403 cancelada também no Taxone.
  - DECOLAR "São Paulo (IBGE 3550308) - Erro 637..." (34136625, pasta "08- Dezembro / 26"): Marcelo 12:12 pede ao Andrés que reproduza o cenário em homologação.
  - ENVU/EY "Envu _ Confrontos Fiscais – 11/2026 | Validação de Dados e Retenções na Fonte" (Gabriela 12:48, NFs 580 e 246118 integradas no Taxone) → sem atividade existente e só e-mail J2R nesta execução → ignorado (se a EY/ENVU responder, vai para a triagem).
  - FIAP "[FIAP] EFD Contribuições" (Lucimara 12:34, cobra retorno do Rogério sobre o arquivo 09/2026) → sem atividade existente e só e-mail J2R → ignorado (se a FIAP responder, cria em ALURA Dez/26).
- Sem criações → sem Teams. Etapa 2/3: sem mudança de estimativas; sem apontamentos novos; Welder segue sem equipe.
- **Último e-mail processado: 2026-12-09T15:48:46Z**

### 09/12/2026 14:05 (BRT)
- Etapa 1: 1 e-mail novo — Daniela Alves (ENVU, 13:34) em "Envu _ Confrontos Fiscais – 11/2026 | Validação de Dados e Retenções na Fonte" (NFs 3521/3339 Malinovski: CSRF manual). Conversa agora tem e-mail do cliente → criada **34160911** na triagem (ENVU, 2 contratos) com o histórico (Eloisa/EY 08/12 23:45, Gabriela 09/12 12:48, Daniela 13:34). Solicitante: Eloisa Pereira (EY) / Daniela Alves (ENVU). Teams "aguarda triagem" enviado (HTTP 202).
- Etapa 3: apontamento 29425526 (Lucimara, CF, 1h, 09/12 09:45) em 34133964 "REINF - PM3 Erro transmissão" → espelhado em ALURA CF 34088638 (apontamento 29425614).
- Etapa 2: ALURA CF 24h − 1h real − 13h reservadas (34133964 4h−1h + demais) = 10h livres (sem mudança de estimativas). Welder segue sem equipe.
- **Último e-mail processado: 2026-12-09T16:34:49Z**

### 09/12/2026 15:05 (BRT)
- Etapa 1: 1 e-mail novo — Giulia Zaninete (Logicalis, 14:36) "AJUSTE NO LANÇAMENTO NA NF 000029731 - PTLS 0007" (valores divergentes na entrada; planilha 29731.xlsx anexa) → criada **34161307** na triagem (Logicalis, 2 contratos). Teams "aguarda triagem" enviado (HTTP 202).
- Etapa 3: apontamento 29425657 (Lucimara, CF, 0,5h, 07/12 10:00, lançado hoje) em 34149813 "946 - Rejeição…" (CAF) → espelhado em CAF CF 34145433 (apontamento 29426130). O Artia recusou 10:00 (usuário da integração já tem 09:30–10:30 no espelho 29413655); espelho lançado às 10:30, com a observação.
- Etapa 2: CAF CF 5h − 0,5h real − reservas (34142202 4h; 34149813 2h − 1,5h = 0,5h) = 0h livre (sem mudança). ALURA CF 10h livres. Welder segue sem equipe.
- **Último e-mail processado: 2026-12-09T17:37:04Z**

### 09/12/2026 16:05 (BRT)
- Etapa 1: 2 e-mails novos, ambos em conversas existentes:
  - DECOLAR "Erro 637" (34136625): Andrés 15:25 — cenário criado em homologação (RPS 11440), travou com "ERRO XML" (paisTomador=04525 não é código BACEN; Portugal = 6076); pergunta o formato esperado (6076/06076), se o RPS será transmitido à Prefeitura após correção e reitera as 3 perguntas de 03/12.
  - AVIVA "ACESSO EMISSÃO DE NF TRACKER USUARIO" (34157204, triagem): Lucimara 15:25 — perfil da Maria Souza alterado para IMP/EXP/DOWNLOAD/EMISSOR/REVISOR; pede validação.
- Sem criações → sem Teams.
- Etapa 3: apontamento 29426555 (Deocleciano, ABAP, 0,5h, 04/12 11:30) em 34155298 "Logicalis - Cronograma…" (movida para a pasta Logicalis "11- Dezembro / 26" 6811442) → espelhado em ABAP 34088473 (apontamento 29426746).
- Etapa 2: Logicalis Dez/26 ABAP 4h − 0,5h real − reservas (34133953 3h; 34155298 3h − 0,5h = 2,5h) = **−2h** (estimativas manuais de 3h acima do saldo; atenção). CF 20h − 0 real − 34135514 3h = 17h livres. CAF CF 0h; ALURA CF 10h. Welder segue sem equipe.
- **Último e-mail processado: 2026-12-09T18:25:48Z**
- 09/12/2026 17:05 (BRT): sem e-mails novos nem apontamentos novos (último ID 29426746, espelho). Logicalis ABAP segue −2h; Welder segue sem equipe. **Último e-mail processado: 2026-12-09T18:25:48Z**
- 09/12/2026 18:05 (BRT): 1 e-mail — Luana (AVIVA, 17:05) em 34157204 "ACESSO EMISSÃO DE NF TRACKER USUARIO" (triagem): emissão funcionou, falta acesso para gerar relatórios → descrição atualizada. Sem criações/Teams; sem apontamentos novos. **Último e-mail processado: 2026-12-09T20:06:20Z**

### 09/12/2026 19:05 (BRT)
- Etapa 1: 1 e-mail — Gabriela (J2R, 18:07) em 34155988 "PROBLEMAS R-2010 (04/2026)" (CEREAL): DS4 fora do ar; sem tempo hábil até amanhã; orienta ajuste manual nesta competência ou confirmação dos valores da planilha para a J2R ajustar no Taxone → descrição atualizada. Sem criações/Teams.
- Etapa 3: apontamento 29428523 (Deocleciano, ABAP, 2h, 09/12 16:00) em 34155988 → espelhado em CEREAL ABAP 34088684 (apontamento 29428803).
- Etapa 2: 34155988 agora é ABAP com estimativa manual de 4h (pendência "CEREAL sem estimativa" resolvida manualmente). CEREAL ABAP 16h − 2h real − 2h reserva restante = 12h livres; CEREAL CF-TAX ONE 77,5h livres. Welder segue sem equipe.
- **Último e-mail processado: 2026-12-09T21:08:02Z**

### 09/12/2026 20:05 (BRT)
- Etapa 1: 1 e-mail — Gabriela (J2R, 19:08) em 34161307 "AJUSTE NO LANÇAMENTO NA NF 000029731 - PTLS 0007" (Logicalis, triagem): nota integrada ao Taxone com os ajustes; pede conferência → descrição atualizada. Sem criações/Teams.
- Etapa 3: 3 apontamentos do Deocleciano (ABAP, 1h cada: 04/12 14:00, 07/12 13:30, 09/12 13:30) em 34153598 "INC16260991_CHG0731843…" (EY, movida para a pasta 6812767 "01- Dezembro / 26") → espelhados em ABAP 34094062 (29428970, 29428971, 29428972).
- Etapa 2: EY 6812767 ABAP 16h − 3h real − reserva 34153599 2h = 11h livres; CF-TAX ONE 40h − reservas (34153598 4h; 34155299 3h) = 33h livres. Logicalis ABAP segue −2h. Welder segue sem equipe.
- **Último e-mail processado: 2026-12-09T22:09:04Z**
- 09/12/2026 21:05 (BRT): sem e-mails novos nem apontamentos novos (último ID 29428972, espelho). **Último e-mail processado: 2026-12-09T22:09:04Z**
- 09/12/2026 22:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-09T22:09:04Z**
- 09/12/2026 23:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-09T22:09:04Z**
- 10/12/2026 00:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-09T22:09:04Z**
- 10/12/2026 01:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-09T22:09:04Z**
- 10/12/2026 02:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-09T22:09:04Z**
- 10/12/2026 03:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-09T22:09:04Z**
- 10/12/2026 04:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-09T22:09:04Z**
- 10/12/2026 05:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-09T22:09:04Z**
- 10/12/2026 06:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-09T22:09:04Z**
- 10/12/2026 07:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-09T22:09:04Z**
- 10/12/2026 08:05 (BRT): sem e-mails novos nem apontamentos novos. **Último e-mail processado: 2026-12-09T22:09:04Z**
- 10/12/2026 09:05 (BRT):
  - Etapa 1: 1 e-mail novo — "EFD CONTRIBUIÇÕES CTRQ 102026" (Luana Urzeda, AVIVA, 08:54, prioridade alta — erros de PIS/COFINS nas entradas do SPED Contribuições CTRQ 10/2026; pede validar se é CAPERE ou parametrização Tax One) → criada **34173477** na triagem (2 contratos).
  - Teams: 1 card "Chamado aguardando triagem" (AVIVA) — HTTP 202.
  - Etapas 2/3: sem apontamentos novos (maior ID segue 29428972). **Último e-mail processado: 2026-12-10T11:54:22Z**
- 10/12/2026 10:05 (BRT):
  - Etapa 1: 3 e-mails novos.
    - "ATUALIZAÇÃO SISTEMA TAXONE/ONESOURCE" (Maria Rolim, Konica Minolta, 10:02 — dúvida se a atualização do Taxone é necessária e qual a ação da J2R na ECD/Onesource) → novo domínio konicaminolta.com mapeado (1 contrato 6807845) → criada **34173666** na pasta "01- Dezembro / 26" (6811559), Tipo CF, estimativa 2h (saldo CF 16h). Teams "atividade criada no contrato" — HTTP 202.
    - "EFD CONTRIBUIÇÕES CTRQ 102026" (34173477, triagem): Lucimara 09:38 — vai analisar → descrição atualizada.
    - "Dump /MSAFX/SAPLSAFE_PROCESSOS em 30/11/2026" (34133953, Logicalis 6811442): Suporte J2R 09:39 pede ao Deocleciano priorizar → descrição atualizada.
  - Etapa 3: 3 apontamentos novos da Gabriela (CF) espelhados: 29430846 (1h) e 29430992 (4h) em 34154083 ENVU → CF 34115120 (29431182, 29431183); 29431033 (2,5h) em 34155988 CEREAL → CF-TAX ONE 34088683 dividido em 29431186 (10:45-12:00) + 29431187 (14:30-15:45) por conflito com o espelho ABAP 16:00-18:00 e recusa "Horário não permitido" às 18:00/10:45 por 2,5h.
  - Etapa 2: KONICA CF 16h − 2h reserva = 14h livres. CEREAL CF-TAX ONE 77,5h − 2,5h = 75h livres. ENVU CF 720h − 5h real − 25h restantes de 34154083 (estimativa manual 30h) − 2h de 34154082 = 688h livres. Welder segue sem equipe. **Último e-mail processado: 2026-12-10T13:02:21Z**
- 10/12/2026 11:05 (BRT): sem e-mails novos nem apontamentos novos (maior ID 29431187 = espelho próprio). **Último e-mail processado: 2026-12-10T13:02:21Z**
- 10/12/2026 12:05 (BRT): 2 e-mails — Gabriela (11:26) em 34160911 ENVU "Confrontos Fiscais 11/2026" (NFs 3521/3339 importadas em Retidos) e Kleber (CAF TI, 11:57) em 34153597 "Solicitação de apoio..." ("Sem problemas" para o serviço de monitoramento no servidor) → descrições atualizadas. Sem criações/Teams; sem apontamentos novos. **Último e-mail processado: 2026-12-10T14:57:37Z**
- 10/12/2026 13:05 (BRT): 2 e-mails — Daniela (ENVU, 12:54) em 34160911 "Confrontos Fiscais 11/2026" (NF 3521 cancelada, substituída pela NF 3650 com competência 12/2026) → descrição atualizada; Isabela Novaes Vieira (CAF, 13:04) "NF 5281" → criada 34175491 na pasta CAF 6822823 (CF, Flávia, sem estimativa — saldo CF 0h) + Teams "Atividade criada no contrato" com aviso de sem saldo (202). Sem apontamentos novos (maior ID 29431187). **Último e-mail processado: 2026-12-10T16:04:17Z**
- 10/12/2026 14:05 (BRT): 6 e-mails / 4 conversas.
  - VERO "Urgente: processamento de notas NFSe Lafaiete / Brasília" (Welder 13:56 encaminha ao suporte; Rosana Paiva pede novo ticket TR e ajuste igual ao de Lafaiete para Brasília) → criada 34175837 na triagem (VERO tem 2 contratos; CF, Flávia, sem estimativa) + Teams "Ticket aguardando triagem" (202).
  - Descrições atualizadas: 34173477 AVIVA "EFD CONTRIBUIÇÕES CTRQ 102026" (Luana 13:32 erros M400/M800 natureza de receita; Lucimara 13:57); 34173666 KONICA "ATUALIZAÇÃO SISTEMA TAXONE/ONESOURCE" (Suporte 13:59 resposta RT/ECD/Onesource; Juarez 14:04 propõe reunião); 34155988 CEREAL "PROBLEMAS R-2010" (Patricia 13:45: ajustes manuais concluídos).
  - Sem apontamentos novos (maior ID 29431187). **Último e-mail processado: 2026-12-10T17:04:14Z**
- 10/12/2026 15:05 (BRT): 2 e-mails → descrições atualizadas: 34173666 KONICA (Maria Rolim 14:21: dúvida era ECF; novo sistema de gestão tributária a partir de 01/2027; campos IBS/CBS não chegam ao TaxOne; reunião com Juarez às 15h30) e 34175837 VERO Brasília (Flávia 14:35 pede esclarecimentos ao Welder). Sem criações/Teams; sem apontamentos novos (maior ID 29431187). **Último e-mail processado: 2026-12-10T17:35:20Z**
- 10/12/2026 16:05 (BRT): 4 e-mails / 4 conversas.
  - Criadas na triagem (CF, Flávia, sem estimativa) + Teams "Ticket aguardando triagem" (3x HTTP 202): **34176885** Sonaca "Carga e importação no Tax one das tabelas SAFX04,SAFX2013, SAFX07, SAFX08 e SAFX09" (Jessica Picirilli, 16:01 — 1º e-mail do cliente Sonaca; domínio sonaca-es.com sem contrato mapeado); **34176886** Logicalis "Retido - PTLS" (Jaqueline Fonseca 15:23, reprocessar retidos 11/2026); **34176887** Logicalis "INSS - PTLS" (Jaqueline 15:22, NFs 589 e 590 faltando no INSS).
  - Descrição atualizada: 34173477 AVIVA "EFD CONTRIBUIÇÕES CTRQ 102026" (Luana 15:22: registros A100 de entrada e saída não carregados).
  - Obs.: o Artia remove o caractere "→" das descrições (usar "-" nas próximas).
  - Sem apontamentos novos (maior ID 29431187). **Último e-mail processado: 2026-12-10T19:01:40Z**
- 10/12/2026 17:05 (BRT): 2 e-mails.
  - VERO "Validação de emissão de NFS-e - Filial 0205 Florianópolis (VEROSUST-10528)" (Alana Duarte 16:35) → criada **34177157** na triagem (CF, Flávia, sem estimativa) + Teams "Ticket aguardando triagem" (202).
  - 34173477 AVIVA "EFD CONTRIBUIÇÕES" (Lucimara 16:24, verificando) → descrição atualizada; constatado que a Flávia já triou (resp. Lucimara, 2h), ainda na pasta de triagem.
  - Sem apontamentos novos (maior ID 29431187). **Último e-mail processado: 2026-12-10T19:35:40Z**
- 10/12/2026 18:05 (BRT): 1 e-mail — Suporte J2R (17:50) em 34177157 VERO "Validação de emissão de NFS-e - Filial 0205 Florianópolis" (direcionada ao analista; Marcelo Garcia incluído) → descrição atualizada. Sem criações/Teams; sem apontamentos novos (maior ID 29431187). **Último e-mail processado: 2026-12-10T20:50:54Z**
- 10/12/2026 19:05 (BRT): 1 e-mail — Lucimara (18:16) em 34173477 AVIVA "EFD CONTRIBUIÇÕES CTRQ 102026" (saídas já contempladas; obrigação entregue; mapeamento item a item dos erros restantes) → descrição atualizada. Sem criações/Teams; sem apontamentos novos (maior ID 29431187). **Último e-mail processado: 2026-12-10T21:16:58Z**
- 10/12/2026 20:05 (BRT): sem e-mails novos nem apontamentos novos (maior ID 29431187). **Último e-mail processado: 2026-12-10T21:16:58Z**
- 10/12/2026 21:05 (BRT): 1 e-mail - Deocleciano (20:28) em 34133953 Logicalis "Dump /MSAFX/SAPLSAFE_PROCESSOS" (análise ST22: estrutura não inicializada; servidores br05vslsap12/15; erro só em 30/11 e 02/12; recomenda acompanhar) → descrição atualizada. Etapa 3: 2 apontamentos novos do Deocleciano - 29436939 (1h, 07/12, 34155298) espelhado em ABAP 34088473 (29436950); 29436936 (3h, 10/12, 34133953) **NÃO espelhado**: Artia recusou por limite do esforço estimado da atividade de saldo ABAP Logicalis (saldo esgotado; aguarda decisão). Etapa 2: ABAP Logicalis segue −2h (4h − 4,5h real − reserva 34155298 1,5h). Sem criações/Teams. **Último e-mail processado: 2026-12-10T23:28:22Z**
- 10/12/2026 22:05 (BRT): sem e-mails novos nem apontamentos novos (maior ID 29436950; 29436936 segue pendente por limite do saldo ABAP Logicalis). **Último e-mail processado: 2026-12-10T23:28:22Z**
- 10/12/2026 23:05 (BRT): sem e-mails novos nem apontamentos novos (maior ID 29436950; 29436936 segue pendente). **Último e-mail processado: 2026-12-10T23:28:22Z**
- 11/12/2026 00:05 (BRT): sem e-mails novos nem apontamentos novos (maior ID de consultor 29436939; 29436936 segue pendente). **Último e-mail processado: 2026-12-10T23:28:22Z**
- 11/12/2026 01:05 (BRT): sem e-mails novos nem apontamentos novos (29436936 segue pendente). **Último e-mail processado: 2026-12-10T23:28:22Z**
- 11/12/2026 02:05 (BRT): sem e-mails novos nem apontamentos novos (29436936 segue pendente). **Último e-mail processado: 2026-12-10T23:28:22Z**
- 11/12/2026 03:05 (BRT): sem e-mails novos nem apontamentos novos (29436936 segue pendente). **Último e-mail processado: 2026-12-10T23:28:22Z**
- 11/12/2026 04:05 (BRT): sem e-mails novos nem apontamentos novos (verificação completa nov-dez: maior ID de consultor 29436939; 29436936 segue pendente). **Último e-mail processado: 2026-12-10T23:28:22Z**
- 11/12/2026 05:05 (BRT): sem e-mails novos nem apontamentos novos (29436936 segue pendente). **Último e-mail processado: 2026-12-10T23:28:22Z**
- 11/12/2026 06:05 (BRT): sem e-mails novos nem apontamentos novos (29436936 segue pendente). **Último e-mail processado: 2026-12-10T23:28:22Z**
- 11/12/2026 07:05 (BRT): sem e-mails novos nem apontamentos novos (29436936 segue pendente). **Último e-mail processado: 2026-12-10T23:28:22Z**
- 11/12/2026 08:05 (BRT): sem e-mails novos nem apontamentos novos (verificação completa nov-dez; 29436936 segue pendente). **Último e-mail processado: 2026-12-10T23:28:22Z**
- 11/12/2026 09:05 (BRT): 4 e-mails.
  - Tiago Almeida (Loja Elétrica, 09:03) "Solicitação de suporte – Pendência no envio da EFD-Reinf (nível alto)" → criada **34178058** na pasta "01 - Dezembro / 26" (CF, 2h; saldo CF 50h − 0h real − reservas 34133949 2h e 34135513 1h = 47h → estimativa 2h; agora 45h livres). Teams "atividade criada no contrato" (HTTP 202).
  - Marivaldo Gonçalves (palladiumhotelgroup.com, 08:18) "FileZilla" + resposta da Flávia (08:32) → domínio **sem mapeamento** → criada **34178059** na triagem (CF, sem estimativa, Solicitante Marivaldo). Teams "aguardando triagem" (HTTP 202). Pendente: confirmar contrato da Palladium.
  - Luana (AVIVA, 08:53) agradece à Lucimara em 34173477 "EFD CONTRIBUIÇÕES CTRQ 102026" → descrição atualizada.
  - Sem apontamentos novos (29436936 segue pendente). **Último e-mail processado: 2026-12-11T12:04:16Z**
- 11/12/2026 10:05 (BRT): 2 e-mails em conversas existentes (sem Teams): Suporte J2R (09:08, direciona ao analista) em 34178058 "Pendência no envio da EFD-Reinf" (Loja Elétrica); Marcelo Garcia (09:20: Florianópolis aderiu ao emissor nacional; certificado vencido na base de testes; DFe já converte RPS→DPS; IBS/CBS no mesmo padrão das demais prefeituras) em 34177157 VERO "Validação de emissão de NFS-e - Filial 0205 Florianópolis" → descrições atualizadas. Sem apontamentos novos (verificação completa; 29436936 segue pendente). **Último e-mail processado: 2026-12-11T12:20:34Z**
- 11/12/2026 11:05 (BRT): 6 e-mails.
  - Leticia Cordeiro (Logicalis, 10:49) "Erro TAX ONE - Faturamento" (NFs 230641, 231067 e 231068 da PTLS Barueri fora do relatório) → criada **34179006** na triagem (2 contratos; CF, sem estimativa). Teams "aguardando triagem" (HTTP 202).
  - 34178059 "FileZilla" (Palladium): Flávia 10:57 - acesso realizado com sucesso → descrição atualizada.
  - 34178058 "Pendência no envio da EFD-Reinf" (Loja Elétrica): Flávia 10:38 pede acesso ao Onesource BR (sem credenciais no e-mail); Tiago 10:44 pede ao Fernando → descrição atualizada. Flávia triou: responsável Lucimara, estimativa manual **4h** → saldo CF Loja Elétrica 50h − 0 real − reservas (2h + 1h + 4h) = **43h** livres.
  - ENVU (Thales/EY): 34160911 "Confrontos Fiscais" (10:36, NFs 580/246118/3339 corretas; 3521 cancelada desconsiderada) e 34154083 "Relatorios Fechamento 11.2026" (10:11, NF 1134 ok; NF 6403 cancelada) → descrições atualizadas.
  - Sem apontamentos novos (verificação completa; 29436936 segue pendente). **Último e-mail processado: 2026-12-11T13:58:04Z**
- 11/12/2026 12:05 (BRT): 2 e-mails.
  - Palladium tem contrato: a Flávia moveu 34178059 "FileZilla" para PS_019_2023 - PALLADIUM - SUPORTE TAX ONE, pasta 6822836 (saldos CT/CF/ABAP/GS 5h cada) → mapeamento incluído na tabela.
  - Flávia 11:47 "RES: EFD Contribuição" (Marivaldo 08:01 pergunta como resolver erro; Flávia reativou o usuário e resetou a senha - senha não copiada) → criada **34179475** na pasta 6822836 (CF, estimativa 2h, Flávia, Solicitante Marivaldo Gonçalves). Teams "atividade criada no contrato" (HTTP 202).
  - Lucimara 11:07 "Acesso Onesource" (FIAP, só e-mail J2R, sem atividade existente) → ignorado.
  - Etapa 3: apontamento 29440315 (Flávia, GS, 0,5h, 11/12 10:30) em 34178059 → espelhado em GS 34145506 (29440505). 29436936 segue pendente.
  - Etapa 2: PALLADIUM CF 5h − 0 − reservas (34178059 1h; 34179475 2h) = 2h livres; GS 5h − 0,5h = 4,5h. **Último e-mail processado: 2026-12-11T14:47:32Z**
- 11/12/2026 13:05 (BRT): 2 e-mails.
  - Gabriela 12:50 "RE: Envu- Relatorios Fechamento 11.2026 BLOCO K" (Bloco K nov/2026 importado para os estabelecimentos 0002 e 0004, pede conferência) → descrição de 34154083 atualizada.
  - Lucimara 12:39 "Evento de encerramento REINF R-4099 e R-2099" (FIAP, só e-mail J2R, sem atividade existente) → ignorado.
  - Etapa 3: apontamento 29440637 (Lucimara, CF, 0,5h, 11/12 10:30) em 34178059 → espelhado em CF 34145504 (29440851, às 11:00). 29436936 segue pendente.
  - Etapa 2: PALLADIUM CF 5h − 0,5h espelhada − reservas (34178059 1h−0,5h=0,5h; 34179475 2h) = 2h livres. **Último e-mail processado: 2026-12-11T15:50:42Z**
- 11/12/2026 14:05 (BRT): 1 e-mail - Gabriela 14:00 em 34176887 "INSS - PTLS" (Logicalis, triagem): NFs 589/590 já constam no Taxone (relatório de conferência INSS anexo), pergunta em qual relatório/obrigação não aparecem → descrição atualizada. Sem apontamentos novos (verificação completa; 29436936 segue pendente). **Último e-mail processado: 2026-12-11T17:00:24Z**
- 11/12/2026 15:05 (BRT): 3 e-mails.
  - CEREAL 34133959 "SAFX52 - 03/2026": Gabriela 14:13 (sem acesso ao DS4 desde quarta; precisa testar requests da Thomson Reuters e desenvolvimento REINF dez; PS4 ok) e Rhita/EPI-USE 14:17 (DEV fora para atualização SAP; acessar na próxima semana) → descrição atualizada (cabeçalho corrigido para a pasta Dez/26 do contrato CEREAL).
  - Loja Elétrica 34178058 "EFD-Reinf": Fernando Medeiros 14:30 - usuários já criados para Gabriela, Lucimara e Welder; pergunta se faltam permissões → descrição atualizada.
  - Sem apontamentos novos (verificação completa; 29436936 segue pendente). **Último e-mail processado: 2026-12-11T17:31:06Z**
- 11/12/2026 16:05 (BRT): 4 e-mails.
  - Caroline Araújo (Palladium) 15:55 "REINF - INSS" (arquivo INSS só trouxe 3 fornecedores; RCR manual não sai no relatório) → criada **34181665** na pasta 6822836 (CF, estimativa 2h = saldo CF disponível, Flávia, Solicitante Caroline). Teams "atividade criada no contrato" (HTTP 202).
  - Maria de Sousa Alves (AVIVA) 15:12 "Instabilidade para emissão de nota" (prioridade alta, NF devolução, fornecedor aguardando) → AVIVA 2 contratos → criada **34181666** na triagem (CF, sem estimativa, Flávia, Solicitante Maria). Teams "aguardando triagem" (HTTP 202).
  - Rhita/EPI-USE 15:58 em 34133959 "SAFX52" (servidor DEV alterado; incluir novo host do DS4 no arquivo hosts - IP não copiado) → descrição atualizada.
  - Flávia 15:10 em 34178058 Loja Elétrica (usuários Onesource Tax One UAT/PROD existem; desconsiderar pedido de Onesource BR) → descrição atualizada.
  - Etapa 3: apontamento 29442528 (Flávia, GS, 0,5h, 11/12 13:30) em 34180324 "Palladium - Usuário Tax One Bloqueado" (criada e encerrada pela Flávia) → espelhado em GS 34145506 (29443136).
  - Etapa 2: PALLADIUM CF 5h − 0,5h − reservas (34178059 0,5h; 34179475 2h; 34181665 2h) = 0h livres (34180324 encerrada, sem reserva); GS 5h − 1h = 4h. **Último e-mail processado: 2026-12-11T18:58:59Z**
- 11/12/2026 17:05 (BRT): 4 e-mails.
  - AVIVA 34181666 "Instabilidade para emissão de nota" (triagem): Roger 16:53 (SEFAZ-BA amarela no portal de disponibilidade da NF-e, emissão indisponível) e Luana 16:58 (validaram antes e todos estavam verdes; tentativa foi mais cedo) → descrição atualizada.
  - Palladium 34181665 "REINF - INSS": Lucimara 16:26 (reunião com Caroline segunda 14/12 9h30) → descrição atualizada.
  - Lucimara 16:33 "RES: Evento de encerramento REINF R-4099 e R-2099" (FIAP, só J2R, sem atividade) → ignorado.
  - Observado: Flávia moveu 34179006 "Erro TAX ONE - Faturamento" para Logicalis 6811442 (resp. Gabriela); 34178059 "FileZilla" encerrada (sem reserva) → PALLADIUM CF 5h − 0,5h − (34179475 2h; 34181665 2h) = 0,5h livre; CAF: atividades 34149813/34142202 aparecem agora na pasta 6830102 (espelhos existentes mantidos); Flávia criou "caf" 34181902 na triagem (manual, sem descrição).
  - Sem apontamentos novos (verificação completa; 29436936 segue pendente). **Último e-mail processado: 2026-12-11T19:58:39Z**
- 11/12/2026 18:05 (BRT): 4 e-mails.
  - Criada **34182286** "Mensageria- REINF" na triagem (Sucafina - sucafina.com, cliente não mapeado; CF, Flávia, sem estimativa; Solicitante Paula Resende): R-2099/R-4099 em processamento no Tax One desde 16:57 sem chegar à mensageria. Teams "aguardando triagem" (HTTP 202).
  - AVIVA 34181666 "Instabilidade para emissão de nota": Roger 17:46 (erro já era falta de serviço da SEFAZ-BA, que segue fora) → descrição atualizada.
  - Logicalis 34135514 "RITM0254678 - SPED ECD 2025": Gabriela 17:27 (livros auxiliares de Fornecedores e Imobilizado validados; pendência no de Clientes - fonte/largura; chamado TR #208871 aberto) → descrição atualizada.
  - Gabriela 17:30 "ENC: NOTAS PTLS - SAP X TAXONE 11.2026" (encaminhamento interno de e-mails antigos da Giulia/Logicalis, só J2R, sem atividade) → ignorado.
  - Etapa 3: 11 apontamentos novos da Gabriela (CF) espelhados (ver mapa): ENVU → CF 34115120; Logicalis ECD → CF 34088472. Descoberto que 08:00 e 08:30 também dão "Horário não permitido" (jornada do usuário da integração começa às 09:00). **Pendentes 3h ENVU** (29445380 0,5h em 07/12; 29445424 2,5h em 09/12) por falta de horário livre do usuário da integração nessas datas.
  - Etapa 2: ENVU CF 720h − 5h − 20,5h novas espelhadas (+3h pendentes) → folga ampla. Logicalis CF 20h − 4,5h espelhadas = 15,5h (34135514 com estimativa manual 5h, 4h reais registradas). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 11/12/2026 19:05 (BRT): sem e-mails novos. Etapa 3: 2 apontamentos novos da Gabriela em 34160911 "Confrontos Fiscais" (ENVU) espelhados em CF 34115120 (29446399 1,5h; 29446400 0,5h). Pendentes: 3h ENVU (29445380/29445424) e 3h ABAP Logicalis (29436936). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 11/12/2026 20:05 (BRT): sem e-mails novos e sem apontamentos novos (verificação completa, total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 11/12/2026 21:05 (BRT): sem e-mails novos e sem apontamentos novos (verificação completa, total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 11/12/2026 22:05 (BRT): sem e-mails novos e sem apontamentos novos (verificação completa, total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 11/12/2026 23:05 (BRT): sem e-mails novos e sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 14/12/2026 00:05 (BRT): sem e-mails novos e sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 14/12/2026 01:05 (BRT): sem e-mails novos e sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 14/12/2026 02:05 (BRT): sem e-mails novos e sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 14/12/2026 03:05 (BRT): sem e-mails novos e sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 14/12/2026 04:05 (BRT): sem e-mails novos e sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 14/12/2026 05:05 (BRT): sem e-mails novos e sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 14/12/2026 06:05 (BRT): sem e-mails novos e sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 14/12/2026 07:05 (BRT): sem e-mails novos e sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 14/12/2026 08:05 (BRT): sem e-mails novos e sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-11T20:46:16Z**
- 14/12/2026 09:05 (BRT): 2 e-mails.
  - Criada **34193975** "Rejeição: IE do local de Entrega não informada" na triagem (CAF - Isabela Novaes Vieira, 09:03; notas de faturamento parando por rejeição de IE). CAF passou a ter 2 contratos (pasta 6830102 "PS - 000176_2025 - CAF - SUPORTE ONE SOURCE DFE", criada pela Flávia em 11/12) → triagem; mapeamento atualizado. Teams "aguardando triagem" (HTTP 202).
  - DECOLAR 34136625 "Erro 637": Marcelo 08:30 (paisTomador com zero à esquerda, 06076; RPS será transmitido à homologação; precisa da nota rejeitada para responder às 3 perguntas de 03/12) → descrição atualizada.
  - Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-14T12:03:50Z**
- 14/12/2026 10:05 (BRT): 1 e-mail - Flávia 09:32 em 34193975 "Rejeição: IE do local de Entrega não informada" (CAF, triagem): notas aprovadas → descrição atualizada. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-14T12:32:16Z**
- 14/12/2026 11:05 (BRT): 4 e-mails, só atualizações de descrição (sem Teams): 34182286 "Mensageria- REINF" (Sucafina, triagem - Gabriela: encerramento processado às 18h15 de 11/12); 34176886 "Retido - PTLS" (Logicalis, triagem - retidos reprocessados, NF 6655 com série diferente); 34154083 "Envu- Relatorios Fechamento 11.2026" (Eloisa/EY: divergências K200/K250/K255 estab. 0002); 34179006 "Erro TAX ONE - Faturamento" (Logicalis Dez/26 - NF 230641 sem "Situação" no SAP; 231067/231068 com CNPJ "DISPENSADO"). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-14T13:59:03Z**
- 14/12/2026 12:05 (BRT): 5 e-mails.
  - Criada **34201708** "VALOR CRÉDITO PRESUMIDO POR NOTA - PTLS AM 0003" na triagem (Logicalis - Giulia Zaninete, 11:50; crédito presumido da filial 0003 AM ausente no C195/C197, SPED a entregar hoje). Teams "aguardando triagem" (HTTP 202).
  - CAF 34193975 (triagem): Isabela 11:54 pede aprovação das notas 7095, 7094, 7092 e 261 → descrição atualizada.
  - DECOLAR 34136625 "Erro 637" (3 e-mails de Andrés, 11:32-11:34): paisTomador resolvido; novos retornos 1655/1651 em homologação; enviada a nota rejeitada (RPS 14296); pergunta sobre erro de conexão em Barueri → descrição atualizada.
  - Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-14T14:54:34Z**
- 14/12/2026 13:05 (BRT): 1 e-mail - Deocleciano 12:16 em 34155298 "Logicalis - Cronograma - Agendamento de Jobs OBTI /MSAFX/" (Logicalis Dez/26): resumo da execução dos jobs (SM37 e WebService) → descrição atualizada. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-14T15:16:56Z**
- 14/12/2026 14:05 (BRT): 1 e-mail - "EFD Contribuições 10-2026" (Lucimara → Sonaca, só J2R, sem atividade existente) → ignorado. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-14T16:22:00Z**
- 14/12/2026 15:05 (BRT): 5 e-mails.
  - Criada **34202825** "NF 2348 ERRO EMISSÃO" na triagem (AVIVA - Luana Urzeda, 14:26, prioridade alta; NF de devolução rejeitada com CNPJ inválido, CNPJ ativo na Receita). Teams "aguardando triagem" (HTTP 202).
  - CAF 34193975 (triagem): Suporte 14:28 "notas aprovadas" + Isabela 14:49 agradece → descrição atualizada.
  - Loja Elétrica 34133949 "Relatório de Saldos de Estoques": Rodrigo cobrou status (10:55); Gabriela 14:29 promete retorno até 16/12 (simulação + reunião com o fiscal); Rodrigo 14:41 aguarda → descrição atualizada.
  - Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-14T17:49:43Z**
- 14/12/2026 16:05 (BRT): 2 e-mails (Lucimara), só atualizações (sem Teams): 34178058 "Pendência no envio da EFD-Reinf" (Loja Elétrica - resolvido após renovação do certificado digital e desbloqueio dos lotes); 34133964 "REINF - PM3 Erro transmissão" (ALURA - caso encaminhado ao Rafael Gomes/FIAP, antes com a Késia). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-14T18:18:11Z**
- 14/12/2026 17:05 (BRT): 2 e-mails. Roger 16:49 em 34202825 "NF 2348 ERRO EMISSÃO" (AVIVA, triagem): em análise → descrição atualizada. "Evento de encerramento REINF R-4099 e R-2099" (Lucimara → Rafael/FIAP, só J2R, sem atividade) → ignorado. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-14T19:49:32Z**
- 14/12/2026 18:05 (BRT): 1 e-mail. Lucimara 17:44 em 34181665 "REINF - INSS" (PALLADIUM, pasta 6822836): pós-reunião, notas de alguns fornecedores não geradas nas SAFX07/SAFX09 (R-2010); aguarda análise da Caroline → descrição atualizada (sem Teams). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-14T20:44:20Z**
- 14/12/2026 19:05 (BRT): 1 e-mail. Gabriela 18:18 em 34154083 "Envu- Relatorios Fechamento 11.2026" (ENVU, pasta 6817312), assunto BLOCO K: ações para K200 (enviado à Thomson Reuters + ajuste manual paliativo), K250 (reintegração do cadastro do produto) e K255 (revisão na reunião de 15/12) → descrição atualizada (sem Teams). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-14T21:18:44Z**
- 14/12/2026 20:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 14/12/2026 21:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 14/12/2026 22:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 14/12/2026 23:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 14/12/2026 23:30 (BRT): Resumo diário de 14/12 (25 e-mails, 3 criações na triagem, 16 atualizações, 0 espelhos): Teams HTTP 202; e-mail pendente: conector sem Mail.Send.
- 15/12/2026 00:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 15/12/2026 01:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 15/12/2026 02:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 15/12/2026 03:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 15/12/2026 04:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 15/12/2026 05:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 15/12/2026 06:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 15/12/2026 07:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 15/12/2026 08:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-14T21:18:44Z.
- 15/12/2026 09:05 (BRT): 2 e-mails, só atualizações (sem Teams): 34193975 "Rejeição: IE do local de Entrega não informada" (CAF, triagem - Isabela 08:08 pede nova aprovação de notas); 34154083 "Envu- Relatorios Fechamento 11.2026" (ENVU, pasta 6817312 - Eloisa/EY 08:47: item D00001052 ausente no novo TXT, K200 estab. 0004 e K200/K250 estab. 0002; K255 ausente; 86190834 ok). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-15T11:49:24Z**
- 15/12/2026 10:05 (BRT): 1 e-mail. Suporte 09:14 em 34193975 "Rejeição: IE do local de Entrega não informada" (CAF, triagem): notas aprovadas, exceto a 5305 (rejeitada por erro de NCM) → descrição atualizada (sem Teams). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-15T12:15:09Z**
- 15/12/2026 11:05 (BRT): 2 e-mails, só atualizações (sem Teams): 34193975 "Rejeição: IE do local de Entrega não informada" (CAF, triagem - Isabela 10:30 pede aprovar a NF 5311 e a 5305, com NCM corrigido); 34154083 "Envu- Relatorios Fechamento 11.2026" (ENVU, pasta 6817312 - Gabriela 10:58: unidade de medida do D00001052 corrigida em K200/K250 nos estab. 0002 e 0004; K255 reintegrado; critério de filtro do K255 a revisar na reunião de hoje). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-15T13:58:14Z**
- 15/12/2026 12:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-15T13:58:14Z.
- 15/12/2026 13:05 (BRT): 4 e-mails em 3 conversas.
  - DECOLAR 34136625 "Erro 637" (pasta "08- Dezembro / 26"): Marcelo 12:15 — problema na montagem do XML pelo portal DF-e; aberto chamado na Thomson Reuters (#212755) → descrição atualizada (sem Teams).
  - ENVU "ENVU - Mercadorias - Análise Dados TaxOne 11/2026 | Pontos para Validação" (conversa nova com e-mails da EY/ENVU; NF 110 Grillo Embalagens, ajuste de CST/crédito de ICMS; Gabriela 12:55 ajustou e pediu conferência) → criada **34207929** na triagem (2 contratos; CF, Flávia, sem estimativa, Solicitante Thales Reyes). Teams "aguardando triagem" (HTTP 202).
  - Puratos "acesso" (puratos.com, **sem mapeamento**): Giovanni Bottin pediu acesso ao Tracker Center produção; Roger encaminhou ao suporte; Suporte 12:57 criou o usuário (dados de acesso não copiados) → criada **34207930** na triagem (CF, Flávia, sem estimativa, Solicitante Giovanni Bottin). Teams "aguardando triagem" (HTTP 202). Pendente: confirmar contrato da Puratos.
  - Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-15T15:57:38Z**
- 15/12/2026 14:05 (BRT): 2 e-mails, só atualizações (sem Teams): 34193975 "Rejeição: IE do local de Entrega não informada" (CAF, triagem - Isabela 13:18 reforça pedido de aprovação das NFs 5311/5305); 34207930 "acesso" (Puratos, triagem - Flávia 13:06 enviou o link do Tracker Center; link não copiado). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-15T16:20:28Z**
- 15/12/2026 15:05 (BRT): 4 e-mails, só atualizações (sem Teams): 34193975 "Rejeição: IE do local de Entrega não informada" (CAF, triagem - Flávia 14:38 aprovou NFs 5313/5314; 14:53 NF 5305 aprovada após contato via Teams); 34154083 "Envu- Relatorios Fechamento 11.2026" (ENVU, pasta 6817312 - Eloisa/EY 14:10 enviou arquivo sem divergência, Bloco K conferido); 34202825 "NF 2348 ERRO EMISSÃO" (AVIVA, triagem - Luana 14:06 cobra retorno). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-15T17:53:37Z**
- 15/12/2026 16:05 (BRT): 1 e-mail — Isabela (CAF, 15:07) agradece em 34193975 "Rejeição: IE do local de Entrega não informada" (triagem) → descrição atualizada (sem Teams). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-15T18:07:21Z**
- 15/12/2026 17:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-15T18:07:21Z.
- 15/12/2026 18:05 (BRT): 1 e-mail — Patricia (CEREAL, 18:04) em 34138204 "REGISTRO K290, K291 E K292" (pasta "01- Dezembro / 26"): EPIUSE e Cereal estão verificando o cenário com urgência; retorno a seguir → descrição atualizada (sem Teams). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-15T21:05:08Z**
- 15/12/2026 19:05 (BRT): 5 e-mails de Patricia (CEREAL, 18:05–18:07). Criadas 4 atividades CF na pasta "01- Dezembro / 26" (Flávia, 2h cada, Teams 202 x4): 34211639 "NOTAS FISCAIS ESTORNADAS/CANCELADAS NO S/4 - ATIVAS NO TAX ONE" (11/2026 sem erro; ajuste parece resolvido), 34211640 "UNIDADE DE MEDIDA S/4 x TAX ONE" (continua errada após versão 4136), 34211641 "VALOR ERRADO NO SPED FISCAL - SAIDA" e 34211642 "TIPO DE PRODUTO HAWA - COM CRÉDITO DE ICMS" (pergunta se as requests subiram com o 110 de volta). Atualizada 34133959 "SAFX52 - 03/2026" (mesma pergunta, sem Teams). Etapa 2: saldo livre CF-TAX ONE CEREAL ~75h → ~67h. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-15T21:07:59Z**
- 15/12/2026 20:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-15T21:07:59Z.
- 15/12/2026 21:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-15T21:07:59Z.
- 15/12/2026 22:05 (BRT): 1 e-mail — Roger (J2R, 21:47) em 34202825 "NF 2348 ERRO EMISSÃO" (AVIVA, triagem): IE do fornecedor alterada para não habilitado no portal da NF-e, por isso a devolução não é emitida → descrição atualizada (sem Teams). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-16T00:47:37Z**
- 15/12/2026 23:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-16T00:47:37Z.
- 15/12/2026 23:30 (BRT): Resumo diário: Teams HTTP 202 (23 e-mails, 6 criações, 7 atualizações, 0 espelhos); e-mail pendente: conector sem Mail.Send.
- 16/12/2026 00:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-16T00:47:37Z.
- 16/12/2026 01:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-16T00:47:37Z.
- 16/12/2026 02:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-16T00:47:37Z.
- 16/12/2026 03:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-16T00:47:37Z.
- 16/12/2026 04:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-16T00:47:37Z.
- 16/12/2026 05:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-16T00:47:37Z.
- 16/12/2026 06:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-16T00:47:37Z.
- 16/12/2026 07:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-16T00:47:37Z.
- 16/12/2026 08:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-16T00:47:37Z.
- 16/12/2026 09:05 (BRT): 1 e-mail — Luana (AVIVA, 08:43) agradece em 34202825 "NF 2348 ERRO EMISSÃO" (triagem) e vai reportar ao fornecedor → descrição atualizada (sem Teams). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-16T11:44:20Z**
- 16/12/2026 10:05 (BRT): 2 e-mails — Felipe Ueda (Logicalis, 09:12) em 34155298 "Logicalis - Cronograma - Agendamento de Jobs OBTI /MSAFX/" (pasta "11- Dezembro / 26"): cobra o Deocleciano, ainda há jobs no usuário antigo → descrição atualizada (sem Teams); aniversário (Marketing, interno) ignorado. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-16T12:41:23Z**
- 16/12/2026 11:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35). Último e-mail processado permanece 2026-12-16T12:41:23Z.
- 16/12/2026 12:05 (BRT): 1 e-mail — Guillermo Ruiz (Despegar, 11:44) encaminhou ao suporte a cobrança da Gina Araujo (11:31) sobre o erro 103 nos cancelamentos de Barueri (layout das NFs até 02/2026; +40 mil notas a cancelar neste mês) → criada 34213712 "Error 103 cancelamentos Barueri" na pasta DECOLAR "08- Dezembro / 26" (CF, Flávia, 2h; saldo CF-DFe 42h → 40h livres); Teams 202. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-16T14:44:58Z**
- 16/12/2026 13:05 (BRT): 2 e-mails — Rhita Garcia (EPI-USE/CEREAL, 12:19) em 34133959 "SAFX52 - 03/2026": já está em DEV, pode seguir com a validação → descrição atualizada (sem Teams); Isabela Novaes Vieira (CAF, 13:05) pede aprovação da nota 5320 → criada 34213782 "176 - Rejeição: IE do local de Entrega - nota 5320" na triagem (CF, Flávia); Teams 202. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-16T16:05:42Z**
- 16/12/2026 14:05 (BRT): 3 e-mails — conversa "SAFX52 - 03/2026" (34133959): Gabriela Lino (J2R, 13:24) informa que após os ajustes de conexão o erro no DS4 persiste; Rhita Garcia (EPI-USE, 13:44) pede ao Donato/Igor (CEREAL) que orientem → descrição atualizada (sem Teams); comunicado interno do Marketing (assinatura/capa Teams) ignorado. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-16T16:45:09Z**
- 16/12/2026 15:05 (BRT): 1 e-mail — Flávia Rossi (J2R, 14:40) em 34213782 "176 - Rejeição: IE do local de Entrega - nota 5320" (ainda na triagem): ajuste da IE feito, mas a nota foi rejeitada de novo pelo cBenef → descrição atualizada (sem Teams). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-16T17:40:58Z**
- 16/12/2026 16:05 (BRT): 3 e-mails — 2 da Gabriela Lino (J2R, 15:51 e 15:58) em 34133949 "Relatório de Saldos de Estoques" (Loja Elétrica, pasta "01 - Dezembro / 26"): propõe reunião com o fiscal (Adriana/Evandro) em 17/12 ou 18/12 às 11h e envia o resultado do almoxarifado "EC - Estoque Contábil" para avaliação → descrição atualizada (sem Teams); Lucimara (J2R, 15:07) enviou à Sonaca o arquivo EFD ICMS IPI 11/2026 — só e-mail da J2R e sem atividade existente → ignorado. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-16T18:59:11Z**
- 16/12/2026 16:57 (BRT): **ajustes do usuário na rotina** — (1) webhook do Teams trocado pelo novo fluxo (URL só na tarefa agendada); (2) atividades movidas da triagem para o cliente passam a receber estimativa da Etapa 2 pelo Tipo de Atividade, com base nas atividades da pasta; (3) Etapa 2 usa o esforço real das atividades encerradas; (4) domínios de parceiros incluídos (numenit.com, weservice.pro, primeitbr.com.br, ngbilling.com.br etc.); (5) cliente com projeto único encerrado → triagem; (6) "Processo triagem?" = Sim em toda atividade criada.
- 16/12/2026 17:05 (BRT): 1 e-mail — Gabriela Lino (J2R, 16:09) enviou à Loja Elétrica as credenciais do SFTP Taxone UAT/Prod: só J2R, sem atividade existente e com credenciais → ignorado (nada copiado). Revisão única da nova Etapa 2: CAF "01- Dezembro / 26" (6822823) — saldo CF 5h, nenhuma outra atividade CF com consumo na pasta (0,5h espelhado) → 34153597 "Solicitação de apoio durante análise do sistema pelo TI" e 34175491 "NF 5281" passaram de sem estimativa para 2h cada (saldo CF restante ≈ 0,5h); 34138203 (SKY) e 34155296 (CAF DFe) sem pasta/saldo para calcular. Nenhuma atividade da triagem foi movida. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-16T19:09:12Z**
- 16/12/2026 18:05 (BRT): 2 e-mails — Lucimara Alcides (J2R, 17:58) em 34211641 "VALOR ERRADO NO SPED FISCAL - SAIDA" (CEREAL: requests aplicadas, testes unitários em homologação) e Rodrigo Teixeira (Loja Elétrica, 17:48) em 34133949 "Relatório de Saldos de Estoques" (diferença de 9,53 Taxone x SAP em 30/09; itens HAWA classificados como produto acabado, pede ajuda) → descrições atualizadas (sem Teams). Flávia moveu da triagem com estimativa manual (mantida): 34213782 e 34193975 → CAF DFe (1h cada), 34207930 → PURATOS DFe Converter (1h), 34207929 → ENVU aditivo (2h), 34202825 → AVIVA BPO dez (3h), 34201708 → Logicalis dez (2h; saldo CF restante 9h) — retiradas da lista de triagem. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-16T20:58:18Z**
- 16/12/2026 19:05 (BRT): 2 e-mails — Gabriela Lino (J2R, 18:21) em 34154082 "ENVU - Serviços - Análise TaxOne 2ºQ | Ajustes 11/2026" (dados ajustados conforme de/para da EY de 08/12; incluído também o e-mail da Eloisa de 08/12) e Lucimara Alcides (J2R, 18:14) em 34176885 Sonaca (cargas 11/2026 concluídas, apuração IPI/ICMS e EFD ICMS IPI gerada) → descrições atualizadas (sem Teams). Flávia moveu da triagem com estimativa manual (mantida): 34176885 → Sonaca/Alestis 6829819 (3h), 34176886 e 34176887 → Logicalis dez (2h e 3h; saldo CF restante 4h), 34181666 → AVIVA dez (3h), 34182286 → Sucafina 6807846 (1h). Na triagem resta só 34159985 (Progresso). Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-16T21:21:47Z**
- 16/12/2026 20:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 16/12/2026 21:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 16/12/2026 22:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 16/12/2026 23:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 16/12/2026 23:32 (BRT): Resumo diário: Teams HTTP 202; e-mail pendente — o conector agora tem Mail.Send, mas o envio ficou aguardando aprovação e a sessão foi reiniciada antes da resposta (não enviado).
- 17/12/2026 00:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 17/12/2026 01:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 17/12/2026 02:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 17/12/2026 03:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 17/12/2026 04:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 17/12/2026 05:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 17/12/2026 06:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 17/12/2026 07:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 17/12/2026 08:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35, maior ID 29445844); triagem só com 34159985 (Progresso). Último e-mail processado: 2026-12-16T21:21:47Z
- 17/12/2026 09:05 (BRT): 1 e-mail — Isabela Novaes Vieira (CAF, 08:32) "Rejeição: IE do local de Entrega" (pede ajuda com aprovações; notas só em print) → conversa nova, CAF tem 2 contratos → criada 34216749 na triagem (Solicitante e Processo triagem? = Sim; relacionada a 34193975 e 34213782); Teams "aguardando triagem" HTTP 202. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-17T11:32:54Z**
- 17/12/2026 10:05 (BRT): 2 e-mails — Isabela (CAF, 09:28) "RES: Rejeição: IE do local de Entrega" pede liberar a NF 275 → acrescentado em 34216749 (sem Teams); Jessica Picirilli (Sonaca, 09:16) "Troca de senha TAX ONE" (reset de senha; domínio sonaca-es.com sem mapeamento) → criada **34217253** na triagem (CF, Flávia, sem estimativa, Solicitante e Processo triagem? = Sim); Teams "aguardando triagem" HTTP 202. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-17T12:28:12Z**
- 17/12/2026 11:05 (BRT): 3 e-mails — Suporte J2R (10:08 e 10:09) respondeu à Isabela (CAF) "Notas aprovadas" / "Nota aprovada" (NF 275) → acrescentado em 34216749 (triagem); Gina Araujo (Despegar, 10:06) enviou o PDF da nota de exemplo do erro 103 Barueri → acrescentado em 34213712 (Decolar, pasta 08- Dezembro / 26). Só atualizações (sem Teams). Triagem: 34159985, 34216749, 34217253. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-17T13:09:14Z**
- 17/12/2026 12:05 (BRT): 2 e-mails — Igor Moreira Santos (CEREAL, 12:02) "RE: SAFX52 - 03/2026": ajustes de acesso ao DS4 realizados, pede validar → acrescentado em 34133959 (sem Teams); Jessica Picirilli (Sonaca, 11:59) "Suporte" (conversa nova: pede ajuda da Lucimara para entrega da nota Joseense hoje, antes das coletivas; domínio sem mapeamento) → criada **34219094** "Suporte - entrega da nota Joseense" na triagem (CF, Flávia, sem estimativa, Solicitante e Processo triagem? = Sim); Teams "aguardando triagem" HTTP 202. Sem apontamentos novos (total 35). **Último e-mail processado: 2026-12-17T15:02:40Z**
- 17/12/2026 13:05 (BRT): sem e-mails novos; sem apontamentos novos (total 35); triagem: 34159985, 34216749, 34217253, 34219094. Último e-mail processado: 2026-12-17T15:02:40Z
- 17/12/2026 14:05 (BRT): 1 e-mail — Thales Reyes (EY/ENVU, 14:00) "RE: [External] ENVU - Mercadorias - Análise Dados TaxOne 11/2026 | Pontos para Validação" envia à Gabriela o ajuste citado na reunião de status (anexo) → acrescentado em 34207929 (pasta PS_202_2026 Envu Aditivo 2026/27; sem Teams). Sem apontamentos novos (total 35); triagem: 34159985, 34216749, 34217253, 34219094. **Último e-mail processado: 2026-12-17T17:00:53Z**
- 17/12/2026 15:05 (BRT): 2 e-mails — Lucimara (J2R, 14:13) em 34219094 Sonaca "vou enviar convite de reunião" → descrição atualizada (sem Teams); Gabriela (J2R, 14:57) "ENVU Carga 1Quinzena Dezembro 2026" (carga 01-15/12 concluída, resultado anexo) — só J2R e sem atividade existente → ignorado. Triagem manual da Flávia (estimativas manuais mantidas, 1h cada): 34216749 CAF → "PS - 000176_2025 - CAF - SUPORTE ONE SOURCE DFE" 6830102 (resp. Welder); 34217253 e 34219094 Sonaca → Alestis 6829819 (resp. Lucimara). Triagem: só 34159985. Etapa 3: apontamento novo 29479378 (Lucimara, CF, 3h, 01/12 09:00) em 34133970 "Carga Sauipe" (AVIVA) → espelhado 2,5h em CF-TAX ONE 34087181 (29479772, 29479770, 29479771, 29479773); 0,5h pendente por falta de horário livre em 01/12. Total apontamentos consultores: 36. **Último e-mail processado: 2026-12-17T17:57:46Z**
- 17/12/2026 16:05 (BRT): 1 e-mail — Gabriela Lino (J2R, 15:16) em 34207929 ENVU Mercadorias: nota ajustada conforme pedido do Thales, resultado anexo para conferência → descrição atualizada (sem Teams). Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). Triagem: só 34159985. **Último e-mail processado: 2026-12-17T18:17:01Z**
- 17/12/2026 17:05 (BRT): 3 e-mails — Isabela (CAF, 16:44) pede à Flávia aprovar NFs → acrescentado em 34216749 (pasta CAF Suporte OneSource DFe 6830102; sem Teams); Lucimara → Sonaca "Lista de ISS Agosto de 2026" (16:16, conciliação de notas extemporâneas 08/2026 e guia para 28/12, após reunião) e "EFD ICMS IPI 11-2026" (17:01, arquivo gerado após ajuste da NF 40244) — só J2R e sem atividade existente → ignorados. Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). Triagem: só 34159985. **Último e-mail processado: 2026-12-17T20:01:31Z**
- 17/12/2026 18:05 (BRT): 1 e-mail — Welder (J2R, 17:24) respondeu à Isabela (CAF) "notas aprovadas" → acrescentado em 34216749 (sem Teams). Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). Triagem: só 34159985. **Último e-mail processado: 2026-12-17T20:24:08Z**
- 17/12/2026 19:05 (BRT): 2 e-mails (mesma conversa) — Gabriel Rodrigues De Farias (Sonaca/TI, 18:11, prioridade alta) "Erro 403 - [usuário do conector]": conector SAP DF-e (tenant alestis) recebe HTTP 403 no webservice DF-e desde ~17h; + Lucimara (18:14) incluiu Welder e Marcelo Garcia → criada **34226441** "Erro 403 - conector SAP DF-e Alestis" na triagem (CF, Flávia, sem estimativa, Solicitante e Processo triagem? = Sim; título sem o login do conector; URL/IP/token não copiados); Teams "aguardando triagem" HTTP 202. Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). **Último e-mail processado: 2026-12-17T21:14:49Z**
- 17/12/2026 20:05 (BRT): sem e-mails novos; sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. Último e-mail processado: 2026-12-17T21:14:49Z
- 17/12/2026 21:05 (BRT): 1 e-mail - Welder (J2R, 20:15) informou que o erro 403 do conector DF-e (Sonaca/Alestis) foi sanado (token de integração analisado; documento com data de importação incorreta) → acrescentado em 34226441, ainda na triagem (sem Teams). Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). Triagem: 34159985, 34226441. **Último e-mail processado: 2026-12-17T23:15:29Z**
- 17/12/2026 22:05 (BRT): sem e-mails novos; sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. Último e-mail processado: 2026-12-17T23:15:29Z
- 17/12/2026 23:05 (BRT): sem e-mails novos; sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. Último e-mail processado: 2026-12-17T23:15:29Z
- 17/12/2026 23:30 (BRT): Resumo diário de 17/12 (19 e-mails, 3 ignorados; 4 criações na triagem, 3 movidas pela Flávia; 7 atualizadas; 2,5h espelhadas): Teams HTTP 202; e-mail pendente: Mail.Send concedido, aguardando aprovação do usuário para envio.
- 18/12/2026 00:05 (BRT): sem e-mails novos; sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. Último e-mail processado: 2026-12-17T23:15:29Z
- 18/12/2026 01:05 (BRT): sem e-mails novos; sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. Último e-mail processado: 2026-12-17T23:15:29Z
- 18/12/2026 02:05 (BRT): sem e-mails novos; sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. Último e-mail processado: 2026-12-17T23:15:29Z
- 18/12/2026 03:05 (BRT): sem e-mails novos; sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. Último e-mail processado: 2026-12-17T23:15:29Z
- 18/12/2026 04:05 (BRT): sem e-mails novos; sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. Último e-mail processado: 2026-12-17T23:15:29Z
- 18/12/2026 05:05 (BRT): sem e-mails novos; sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. Último e-mail processado: 2026-12-17T23:15:29Z
- 18/12/2026 06:05 (BRT): sem e-mails novos; sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. Último e-mail processado: 2026-12-17T23:15:29Z
- 18/12/2026 07:05 (BRT): sem e-mails novos; sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. Último e-mail processado: 2026-12-17T23:15:29Z
- 18/12/2026 08:05 (BRT): 1 e-mail - Érica Santos (J2R, 08:00) "Boas festas! Nosso agradecimento por mais um ano de parceria" - só J2R e sem atividade existente → ignorado. Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente); triagem: 34159985, 34226441. **Último e-mail processado: 2026-12-18T11:00:46Z**
- 18/12/2026 09:05 (BRT): 1 e-mail - Isabela Novaes Vieira (CAF, 08:39) "URGENTE - IE do local de Entrega" (pede aprovar NFs de faturamento com urgência; notas em print) → conversa nova (assunto diferente de 34216749), CAF tem 2 contratos → criada **34239042** na triagem (CF, Flávia, sem estimativa, Solicitante e Processo triagem? = Sim; relacionada a 34216749); Teams "aguardando triagem" HTTP 202. Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). Triagem: 34159985, 34226441, 34239042. **Último e-mail processado: 2026-12-18T11:39:50Z**
- 18/12/2026 10:05 (BRT): 1 e-mail - Isabela (CAF, 09:55) "RES: URGENTE - IE do local de Entrega" pede aprovar a NF 5334 → acrescentado em 34239042 (sem Teams). Triagem manual da Flávia (estimativas manuais mantidas): 34239042 CAF → "PS - 000176_2025 - CAF - SUPORTE ONE SOURCE DFE" 6830102 (resp. Welder, 1h, severidade Alta); 34226441 Sonaca Erro 403 → Alestis 6829819 (resp. Welder, 2h, severidade Alta). Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). Triagem: só 34159985. **Último e-mail processado: 2026-12-18T12:55:46Z**
- 18/12/2026 11:05 (BRT): 4 e-mails - CAF 34239042 (pasta 6830102): Suporte J2R (10:45, NF 5334 aprovada) e Flávia (10:47, notas aprovadas) → descrição atualizada (sem Teams). AVIVA "Atualização perfil TRACKER": Samara Mendonca Neves (10:31) pede atualizar perfil de 2 usuárias no Tracker para manifestação de NFs + Roger (11:00) pede o usuário de referência → conversa nova, AVIVA tem 2 contratos → criada **34241129** na triagem (CF, Flávia, sem estimativa, Solicitante e Processo triagem? = Sim); Teams "aguardando triagem" HTTP 202. Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). Triagem: 34159985, 34241129. **Último e-mail processado: 2026-12-18T14:00:26Z**
- 18/12/2026 12:05 (BRT): 4 e-mails - Isabela (CAF, 11:20/11:21) agradecimentos → acrescentados em 34216749 e 34239042 (pasta 6830102, sem Teams). Logicalis "MATERIAIS - MERCADORIA": Giulia Zaninete (11:10) relata códigos de material do registro 0200 do SPED variando entre meses (final "=" x ":"), filial 0011 PLOG e outras → conversa nova, Logicalis tem 2 contratos → criada **34242860** na triagem (CF, Flávia, sem estimativa, Solicitante e Processo triagem? = Sim); Teams "aguardando triagem" HTTP 202 (1ª tentativa de criação deu timeout na API sem criar; repetida). Triagem manual da Flávia: 34241129 AVIVA → pasta 6811197 (Roger participante, 1h manual mantida, severidade Média). Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). Triagem: 34159985, 34242860. **Último e-mail processado: 2026-12-18T14:21:22Z**
- 18/12/2026 13:05 (BRT): 2 e-mails - Isabela (CAF, 12:22) "IE do local de Entrega" pede autorizar a NF 5336 → assunto novo, CAF tem 2 contratos → criada **34243642** na triagem (CF, Flávia, sem estimativa, Solicitante e Processo triagem? = Sim; relacionada a 34239042); Teams "aguardando triagem" HTTP 202. Lucimara (J2R, 12:57) "RES: Aviva| Certificado digital" para a AVIVA (pede dados do certificado digital para a API do governo no Tax One) → só e-mail J2R, sem atividade existente → ignorado. Correção: o timeout da API às 12:05 tinha criado sim a atividade (34242857, duplicada de 34242860) → renomeada "[DUPLICADA] MATERIAIS - MERCADORIA" com nota; exclusão fica para a Flávia/usuário. Lição: após timeout em createActivity, aguardar e listar a pasta de destino antes de repetir. Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). **Último e-mail processado: 2026-12-18T15:57:21Z**
- 18/12/2026 14:05 (BRT): 5 e-mails - AVIVA 34241129 "Atualização perfil TRACKER" (pasta 6811197): Suporte J2R (13:22, perfis de Bruna e Samara alterados para IMP/EXP/DOWNLOAD/EMISSOR/REVISOR) e Samara (14:02, "Deu certo sim") → descrição atualizada (sem Teams). CAF 34243642 (triagem): Suporte J2R (13:30, NF 5336 aprovada) e Isabela (13:52, agradecimento) → descrição atualizada (sem Teams). Lucimara (J2R, 13:35) "Livro de entradas CTRQ 11-2026" para a AVIVA → só e-mail J2R, sem atividade existente → ignorado. Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). Triagem: 34159985, 34242860, 34243642, 34242857 (duplicada). **Último e-mail processado: 2026-12-18T17:02:37Z**
- 18/12/2026 15:05 (BRT): 2 e-mails - Suporte J2R (14:45) agradece a confirmação da Samara → acrescentado em 34241129 AVIVA (sem Teams). EY "TaxOne: Acessos - Transações - Validação Sandbox": Gabriela Lino (J2R, 14:49) responde a Alberto Conte (EY, 12:25, citado: pede reunião e lista de transações/acessos SAP para o TaxOne em Sandbox/Dev/Quality) com disponibilidade 21-23/12 e o manual TR do OBTI → conversa com e-mail do cliente, EY tem vários contratos → criada **34245776** na triagem (CF, Flávia, sem estimativa, Solicitante Alberto Conte, Processo triagem? = Sim); Teams "aguardando triagem" HTTP 202. Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). **Último e-mail processado: 2026-12-18T17:49:17Z**
- 18/12/2026 16:05 (BRT): sem e-mails novos, sem apontamentos novos (total 36), triagem inalterada (5 itens, incl. a duplicada 34242857). **Último e-mail processado: 2026-12-18T17:49:17Z**
- 18/12/2026 17:05 (BRT): 1 e-mail - Thales Reyes (EY, 17:02) na conversa "ENVU - Mercadorias - Análise Dados TaxOne 11/2026 | Pontos para Validação" agradece o ajuste e pede mais um no estabelecimento 0004 (De-Para anexo) → acrescentado em 34207929 (pasta 6817310, sem Teams). Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). Triagem inalterada (5 itens, incl. a duplicada 34242857). **Último e-mail processado: 2026-12-18T20:03:37Z**
- 18/12/2026 18:05 (BRT): 2 e-mails - Gabriela Lino (J2R, 17:25 e 17:30) na conversa "SAFX52 - 03/2026" (CEREAL): acesso ao DS4 restabelecido; novos testes ainda com diferenças nos produtos 1000000840, 1000000841 e 1000001180 no estoque O (grupo 2), chamado #213474 devolvido à Thomson Reuters → acrescentados em 34133959 (pasta 6811519, sem Teams). Sem apontamentos novos (total 36; 0,5h de 29479378 segue pendente). Triagem inalterada (5 itens, incl. a duplicada 34242857). **Último e-mail processado: 2026-12-18T20:30:49Z**
- 18/12/2026 19:05 (BRT): 1 e-mail - Thales Reyes (EY, 18:17) na conversa "ENVU - Serviços - Análise TaxOne 2ºQ | Ajustes 11/2026" pede ajuste da NF 179171 (De-Para anexo) → acrescentado em 34154082 (pasta 6817312, status "Atendido (Aguardando validação)", sem Teams). Sem apontamentos novos (total 36). Triagem inalterada (5 itens, incl. a duplicada 34242857). Envio por e-mail dos resumos de 16/12 e 17/12 autorizado pelo usuário, mas a chamada ficou sem aprovação (sessão reiniciada) - não enviado. **Último e-mail processado: 2026-12-18T21:17:55Z**
- 18/12/2026 20:05 (BRT): sem e-mails novos, sem apontamentos novos (total 36), triagem inalterada (5 itens, incl. a duplicada 34242857). Envio dos resumos de 16/12 e 17/12 por e-mail: 2ª tentativa também ficou sem aprovação (sessão reiniciada) - não enviado. **Último e-mail processado: 2026-12-18T21:17:55Z**
- 18/12/2026 21:05 - sem novidades (0 e-mails novos após 21:17:55Z; apontamentos 36, sem novos; triagem inalterada: 5 atividades). Último e-mail processado: 2026-12-18T21:17:55Z.
- 18/12/2026 22:05 - sem novidades (0 e-mails novos após 21:17:55Z; apontamentos 36, sem novos; triagem inalterada: 5 atividades). Envio por e-mail dos resumos de 16/12 e 17/12 tentado novamente às 21:05; a aprovação ficou sem resposta, então nada foi enviado. Último e-mail processado: 2026-12-18T21:17:55Z.
- 18/12/2026 23:05 - sem novidades (0 e-mails novos; apontamentos 36; triagem inalterada: 5). Último e-mail processado: 2026-12-18T21:17:55Z.
- 18/12/2026 23:30 - Resumo diário: Teams HTTP 202; e-mail não enviado (Mail.Send concedido, mas a aprovação do envio ficou sem resposta e a sessão reiniciou).
- 21/12/2026 00:05 - sem novidades (0 e-mails novos desde 18/12 18:17; apontamentos 36, sem novos; triagem inalterada: 5). Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 01:05 - sem novidades (0 e-mails novos - caixa conferida sem filtro, último continua 18/12 18:17; apontamentos 36). Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 02:05 - sem novidades (0 e-mails; apontamentos 36; triagem 5). Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 03:05 - sem novidades (0 e-mails; apontamentos 36; triagem 5). Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 04:05 - sem novidades (0 e-mails; apontamentos 36; triagem 5). Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 05:05 - sem novidades (0 e-mails; apontamentos 36; triagem 5). Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 06:05 - sem novidades (0 e-mails; apontamentos 36; triagem 5). Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 07:05 - sem novidades (0 e-mails; apontamentos 36; triagem 5). Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 08:05 - sem novidades (0 e-mails - caixa conferida sem filtro: total 5341 inalterado desde sexta, último 18/12 18:17; apontamentos 36; triagem 5). Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 09:05 - sem e-mails novos na caixa suporte@ desde 18/12 18:17 (a caixa pessoal do conector recebe normalmente hoje, então a leitura funciona; conferir se a caixa suporte@ está recebendo). Apontamentos 36; triagem 5. Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 10:05 - sem e-mails novos em suporte@ (desde 18/12 18:17); apontamentos 36; triagem 5. Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 11:05 - sem e-mails novos em suporte@ (desde 18/12 18:17); apontamentos 36; triagem 5. Último e-mail processado: 2026-12-18T21:17:55Z.
- 21/12/2026 12:05 - 8 e-mails novos (14:11Z-14:58Z). Descrições atualizadas: 34207929 ENVU Mercadorias e 34154082 ENVU Serviços (Gabriela); 34155988 CEREAL R-2010 04/2026, 34211640 CEREAL Unidade de medida S/4 x TAX ONE e 34211642 CEREAL Tipo de produto HAWA (Patricia cobrando retorno). Criada na triagem 34294675 "AJUDA URGENTE" (Saertex - saertex.com sem mapeamento; desativar recepção de notas na migração do SAP), Teams triagem 202. Auto-resposta da Saertex ignorada. Apontamentos 36 (sem novos); triagem 6. Último e-mail processado: 2026-12-21T14:58:48Z.
- 21/12/2026 13:05 - 2 e-mails novos. Atualizada 34294675 "AJUDA URGENTE" (Flávia pede apoio da Saertex para acesso ao servidor; dados de acesso omitidos). Criada na triagem 34295160 "ESTOQUE - NCM'S ref 11.2026" (Logicalis, 2 contratos; Giulia Zaninete, enc. por Gabriela), Teams triagem 202. Etapa 3: 5 apontamentos novos da Gabriela na Logicalis (6811442) - 2 espelhados em CF 34088472 (29498677, 29498678, 02/12, 3h); 3 de 01/12 (2h) PENDENTES por falta de horário livre do usuário da integração em 01/12. Triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 21/12/2026 14:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos; 2h de 01/12 da Gabriela seguem pendentes); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 21/12/2026 15:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 21/12/2026 16:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 21/12/2026 17:05 - sem e-mails novos em suporte@ (último às 12:51); apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 21/12/2026 18:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 21/12/2026 19:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 21/12/2026 20:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 21/12/2026 21:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 21/12/2026 22:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 21/12/2026 23:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 21/12/2026 23:30 - Resumo diário 21/12: Teams HTTP 202; e-mail pendente (Mail.Send concedido, mas a aprovação do envio ficou sem resposta e o worker reiniciou - nada enviado).
- 22/12/2026 00:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 22/12/2026 01:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 22/12/2026 02:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 22/12/2026 03:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 22/12/2026 04:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 22/12/2026 05:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 22/12/2026 06:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 22/12/2026 07:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 22/12/2026 08:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 7. Último e-mail processado: 2026-12-21T15:51:32Z.
- 22/12/2026 09:05 - 1 e-mail novo. Atualizada 34295160 "ESTOQUE - NCM'S ref 11.2026" com a análise da Gabriela (diferença de NCM por centro no SAP x cadastro único SAFX2013; não é falha de integração). A atividade já havia sido movida pela Flávia para Logicalis 11- Dezembro / 26 (6811442), responsável Gabriela, estimativa 2h mantida (manual); removida da lista de triagem (triagem 6). Apontamentos 41 (sem novos). Último e-mail processado: 2026-12-22T11:30:15Z.
- 22/12/2026 10:05 - 2 e-mails novos, só atualizações de descrição (sem Teams): 34211640 "UNIDADE DE MEDIDA S/4 x TAX ONE" (CEREAL 6811519 - Gabriela 09:29: ajuste da Thomson já aplicado em PS4, vai verificar e retorna hoje) e 33970122 "Erro job ZSAFE017" (Logicalis 6760693 - Felipe Ueda 09:20 cobra atualização do Deocleciano). Apontamentos 41 (sem novos); triagem 6. Último e-mail processado: 2026-12-22T12:29:12Z.
- 22/12/2026 11:05 - 2 e-mails novos. Atualizada 33970122 "Erro job ZSAFE017" (Logicalis - Deocleciano 10:22 propõe encerrar: sem erros desde a mudança do job para o servidor 12). Ignorado: "[Comunicado] Reforma Tributária - Adiamento da vigência" (encaminhamento interno J2R para todos@, sem atividade). Sem Teams. Apontamentos 41 (sem novos); triagem 6. Último e-mail processado: 2026-12-22T13:34:54Z.
- 22/12/2026 12:05 - 3 e-mails novos. Atualizadas 34154082 "ENVU - Serviços - Ajustes 11/2026" (6817312) e 34207929 "ENVU - Mercadorias - Pontos para Validação" (6817310): Thales Reyes (EY) 11:42/11:43 confirma que os ajustes estão ok. Ignorado: "Teste - status diario" (e-mail de teste interno enviado pela própria caixa). Sem Teams. Apontamentos 41 (sem novos); triagem 6. Último e-mail processado: 2026-12-22T14:43:44Z.
- 22/12/2026 13:05 - 1 e-mail novo. Atualizada 34211640 "UNIDADE DE MEDIDA S/4 x TAX ONE" (CEREAL 6811519 - Gabriela 12:55 pede a Daniela Marodin/Rhita Garcia o transporte da request TRQK901445 de DS4 para PS4). Sem Teams. Apontamentos 41 (sem novos); triagem 6. Último e-mail processado: 2026-12-22T15:55:20Z.
- 22/12/2026 14:05 - sem e-mails novos em suporte@; apontamentos 41 (sem novos); triagem 6. Último e-mail processado: 2026-12-22T15:55:20Z.
- 22/12/2026 15:05 - sem e-mails novos em suporte@. Etapa 3: 17 apontamentos novos da Gabriela (CF), total 58. Espelhados 16: CEREAL CF-TAX ONE 34088683 7h (29507056-29507062); EY CF-TAX ONE 34094061 3h (29507070-29507072, 29507074); Loja Elétrica CF 34091492 7h (29507075, 29507076+29507078 divididos, 29507079, 29507081, 29507082). PENDENTE 1h: 29506578 (Loja Elétrica, 09/12 13:00) - 09/12 sem horário livre do usuário da integração. Etapa 2: EY CF-TAX ONE 40h - 3h espelhadas - reservas (34153598 4h; 34155299 3h) = 30h livres. Triagem 6. Último e-mail processado: 2026-12-22T15:55:20Z.
- 22/12/2026 16:05 - sem e-mails novos em suporte@. Etapa 3: 1 apontamento novo (Gabriela, CF, 29507139, 03/12 11:00 1h, Logicalis 34176886) espelhado em CF 34088472 (29507688, deslocado para 17:00 por conflito); total 59. Triagem 6. Último e-mail processado: 2026-12-22T15:55:20Z.
- 22/12/2026 17:05 - 2 e-mails: Thales Reyes (EY, 17:01) em "RE: ENVU Carga 1Quinzena Dezembro 2026" pergunta se o produto K-OTHRINE 2P AGRIC. (NCM 3808.62.90) é agro → criada 34308589 na triagem (ENVU tem 2 contratos; CF, Flávia, sem estimativa); Teams 202. Flávia (16:41) encaminhou "[Decolar] - Urgente: Cancelamento de Notas" (Marcelo 21/12 10:11 à Prefeitura de Barueri e Thomson Reuters, rejeição 103 em ~46 mil cancelamentos) → acrescentado em 34213712 "Error 103 cancelamentos Barueri" (DECOLAR, pasta 08- Dezembro / 26; sem Teams). Sem apontamentos novos (total 59). Triagem 7 (+34308589). Último e-mail processado: 2026-12-22T20:01:57Z.
- 22/12/2026 18:05 - 3 e-mails, só atualizações (sem Teams): Daniela Alves (ENVU, 17:08) confirma que o K-OTHRINE é AGRO (ajuste já feito no D365) e lista itens com grupo de imposto corrigido → 34308589 (triagem); Rhita Garcia (EPI-USE, 17:22) "Request transportada com sucesso" → 34211640 CEREAL Unidade de medida; Gabriela (17:44) pede ao Rodrigo o relatório SAP por partidas e explica os indicadores de produto; vai abrir chamado na Thomson Reuters → 34133949 Loja Elétrica. Etapa 3: 2 apontamentos novos do Marcelo Garcia (CT; 29508843 e 29508847, 01/12 e 02/12 08:00 4h cada) em 34133951 VERO Lafaiete → PENDENTES (sem atividade de saldo CT na pasta VERO DF-E 6811475); total 61. Triagem 7. Último e-mail processado: 2026-12-22T20:44:52Z.
- 22/12/2026 19:05 - sem e-mails novos. Etapa 3: 1 apontamento novo do Marcelo Garcia (CT, 29508990, 21/12 08:00 4h) em 34308736 (DECOLAR, pasta 6811165; acompanhamento das emissões, chamado Thomson, reunião) → PENDENTE (sem saldo CT na pasta). 34133951 VERO Lafaiete foi movida para "09- Dezembro / 26" (6811472), também sem saldo CT. Pendências CT do Marcelo: 12h. Total 62. Triagem 7. Último e-mail processado: 2026-12-22T20:44:52Z.
- 22/12/2026 20:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 22/12/2026 21:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 22/12/2026 22:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 22/12/2026 23:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 22/12/2026 23:30 - Resumo diário: Teams HTTP 202; e-mail pendente (Mail.Send concedido, mas o envio ficou aguardando aprovação e não foi executado - worker reiniciado).
- 23/12/2026 00:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 23/12/2026 01:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 23/12/2026 02:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 23/12/2026 03:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 23/12/2026 04:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 23/12/2026 05:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 23/12/2026 06:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 23/12/2026 07:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-22T20:44:52Z.
- 23/12/2026 08:05 - 2 e-mails ignorados: relatórios automáticos enviados pela própria caixa suporte@ ("Pierre Fabre - Arquivos recebidos em 23/12/2026" e "[PRD] Pierre Fabre - Status 23/12/2026 - ATENCAO"; sem e-mail de cliente, sem atividade; pierre-fabre.com não mapeado). Apontamentos 62 (sem novos). Último e-mail processado: 2026-12-23T10:30:12Z.
- 23/12/2026 09:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-23T10:30:12Z.
- 23/12/2026 10:05 - sem novidades (sem e-mails novos; apontamentos 62). Último e-mail processado: 2026-12-23T10:30:12Z.
- 23/12/2026 11:05 - Sem e-mails novos. Triagem: a Flávia moveu 5 atividades - 34242860 MATERIAIS e 34242857 DUPLICADA (Logicalis 6811442, já com estimativa 4,5h e 2h), 34245776 EY Acessos (EY 6812767, ABAP, estimativa 4h), 34308589 ENVU Carga 1Quinzena (ENVU 6817312, estimativa 2h) - estimativas definidas manualmente, mantidas; 34243642 CAF foi para a raiz do projeto DFe 6830102 (sem saldo, sem estimativa). Na triagem restam 34159985 e 34294675. Etapa 3: 11 apontamentos novos (total 73) - Gabriela: 4 espelhos em CF 34088472 Logicalis (29511750/51/52/53, 6h), 0,5h PENDENTE (09/12 lotado); Marcelo Garcia (CT): 21h PENDENTES (Decolar e VERO sem saldo CT). Saldo CF Logicalis: 20h contratadas e reservas das demais atividades CF somam 40,5h (estouro). Sem notificações Teams. Último e-mail processado: 2026-12-23T10:30:12Z.
- 23/12/2026 12:05 - 1 e-mail: resposta do Rodrigo Teixeira (Loja Elétrica) em "Relatório de Saldos de Estoques" - descrição da 34133949 atualizada (sem Teams). Etapa 2: sem alterações. Etapa 3: 1 apontamento novo (total 74) - Gabriela 29511746 espelhado em CF 34115120 ENVU (29512433, 0,5h). Último e-mail processado: 2026-12-23T14:19:57Z.
- 23/12/2026 13:05 - sem novidades (sem e-mails novos; apontamentos 74). Último e-mail processado: 2026-12-23T14:19:57Z.
- 23/12/2026 14:05 - sem novidades (sem e-mails novos; apontamentos 74). Último e-mail processado: 2026-12-23T14:19:57Z.
- 23/12/2026 15:05 - sem novidades (sem e-mails novos; apontamentos 74). Último e-mail processado: 2026-12-23T14:19:57Z.
- 23/12/2026 16:05 - 2 e-mails, 2 assuntos novos (clientes com 2 contratos → triagem): Brenda Carvalho (VERO, 16:02) encaminha análise sobre NFS-e de 15 dígitos de Conselheiro Lafaiete (limite de 12 do NUM_DOCFIS; 7.551 notas suspensas; retorno até 28/12) → criada **34311088** (CF, Flávia, Solicitante, Processo triagem? = Sim; relacionada a 34133951); Rafael Lauriano (AVIVA, 15:29) responde em "Aviva| Certificado digital" com as informações do certificado pedidas pela Lucimara → criada **34311089**. Teams "aguardando triagem" x2 (HTTP 202). Etapa 2: sem alterações. Etapa 3: sem apontamentos novos (74). Último e-mail processado: 2026-12-23T19:03:03Z.
- 23/12/2026 17:05 - 9 e-mails, todos na conversa VERO NFS-e 15 dígitos: Brenda (16:11) pede prioridade à Flávia; Suporte (16:43) direciona ao Marcelo Garcia → descrição da 34311088 atualizada (sem Teams). Ignorados: resposta automática de férias do André e 6 avisos de falha de entrega (respostas do Suporte de 16:15 e 16:19 não entregues). Etapa 2: sem alterações. Etapa 3: sem apontamentos novos (74). Último e-mail processado: 2026-12-23T19:43:39Z.
- 23/12/2026 18:05 - 1 e-mail: Marcelo Garcia (17:56) confirma o limite de 12 caracteres no layout do TaxOne e informa chamado aberto na Thomson Reuters (nº 214124) → descrição da 34311088 atualizada (sem Teams). Etapa 2: sem alterações. Etapa 3: sem apontamentos novos (74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 23/12/2026 19:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 23/12/2026 20:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 23/12/2026 21:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 23/12/2026 22:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 23/12/2026 23:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 23/12/2026 23:30 - Resumo diário: Teams HTTP 202; e-mail pendente (Mail.Send concedido, mas o envio ficou aguardando aprovação e não foi executado).
- 24/12/2026 00:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 24/12/2026 01:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 24/12/2026 02:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 24/12/2026 03:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 24/12/2026 04:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 24/12/2026 05:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 24/12/2026 06:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 24/12/2026 07:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-23T20:56:28Z.
- 24/12/2026 08:05 - 3 e-mails ignorados: relatórios automáticos enviados pela própria caixa suporte@ ("Pierre Fabre - Arquivos recebidos em 24/12/2026 - 56 XML e 4 template(s)" e "[PRD] Pierre Fabre - Status 24/12/2026 - ERRO") e resposta automática de um destinatário da Pierre Fabre; sem e-mail de cliente, sem atividade (pierre-fabre.com não mapeado). Apontamentos 74 (sem novos). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 09:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 10:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 11:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 12:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 13:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 14:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 15:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 16:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 17:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 18:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 19:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 20:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 21:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 22:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 23:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 24/12/2026 23:30 - Resumo diário: Teams HTTP 202; e-mail pendente (Mail.Send concedido, mas o envio ficou aguardando aprovação e não foi executado).
- 25/12/2026 00:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 25/12/2026 01:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 25/12/2026 02:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 25/12/2026 03:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 25/12/2026 04:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 25/12/2026 05:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 25/12/2026 06:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 25/12/2026 07:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-24T10:30:31Z.
- 25/12/2026 08:05 - 2 e-mails ignorados: relatórios automáticos enviados pela própria caixa suporte@ ("Pierre Fabre - Arquivos recebidos em 25/12/2026 - 6 XML e 2 template(s)" e "[PRD] Pierre Fabre - Status 25/12/2026 - ERRO"); sem e-mail de cliente, sem atividade. Apontamentos 74 (sem novos). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 09:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 10:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 11:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 12:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 13:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 14:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 15:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 16:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 17:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 18:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 19:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 20:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 21:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 22:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 23:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-25T10:30:21Z.
- 25/12/2026 23:30 - Resumo diário: Teams HTTP 202; e-mail pendente (Mail.Send concedido, mas o envio ficou aguardando aprovação e não foi executado; o registro foi feito na execução seguinte porque o worker reiniciou).
- 28/12/2026 00:05 - 5 e-mails ignorados (fim de semana): relatórios automáticos Pierre Fabre enviados pela própria caixa suporte@ de 26/12 e 27/12 ("Arquivos recebidos ... 0 XML e 2 template(s)" e "[PRD] Status - ERRO", 2 por dia) e 1 e-mail interno de marketing (aniversário). Sem e-mail de cliente, sem atividade. Apontamentos 74 (sem novos). Atenção: status PRD Pierre Fabre com ERRO de 24/12 a 27/12. Último e-mail processado: 2026-12-27T10:30:16Z.
- 28/12/2026 01:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-27T10:30:16Z.
- 28/12/2026 02:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-27T10:30:16Z.
- 28/12/2026 03:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-27T10:30:16Z.
- 28/12/2026 04:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-27T10:30:16Z.
- 28/12/2026 05:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-27T10:30:16Z.
- 28/12/2026 06:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-27T10:30:16Z.
- 28/12/2026 07:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-27T10:30:16Z.
- 28/12/2026 08:05 - 2 e-mails ignorados: relatórios automáticos Pierre Fabre enviados pela própria caixa suporte@ ("Arquivos recebidos em 28/12/2026 - 0 XML e 2 template(s)" e "[PRD] Status 28/12/2026 - ERRO"); sem e-mail de cliente. Apontamentos 74 (sem novos). Status PRD Pierre Fabre com ERRO pelo 5º dia seguido (24/12 a 28/12). Último e-mail processado: 2026-12-28T10:30:16Z.
- 28/12/2026 09:05 - sem novidades (0 e-mails; apontamentos 74). Último e-mail processado: 2026-12-28T10:30:16Z.
- 28/12/2026 10:05 (BRT): 1 e-mail — encaminhamento interno da Flávia (09:05) da conversa VERO/Sigamat "Acesso ao Dfe Homologação" (pedido de acesso ao ambiente de homologação do DFe; usuário já criado pela Flávia em 28/12, aguardando retorno do cliente) → criada **34313312** na triagem (VERO tem 2 contratos; CF, Flávia, sem estimativa). Dados de acesso do e-mail não copiados. Teams "Ticket aguardando triagem" (HTTP 202). Sem apontamentos novos (total 74). (Registro feito na execução seguinte.) Último e-mail processado: 2026-12-28T12:05:48Z.
- 28/12/2026 11:05 (BRT): 6 e-mails em 3 conversas:
  - VERO "NFS-e com 15 dígitos em Conselheiro Lafaiete" (34311088, triagem): Marcelo Garcia 10:06 pede SAFX07/SAFX09 de exemplo; Vero 10:08 pede à e45/NG Billing que enviem → descrição atualizada.
  - Logicalis "Cronograma - Agendamento de Jobs OBTI /MSAFX/" (34155298, pasta "11- Dezembro / 26"): Logicalis 10:59 cobra o Deocleciano sobre a alteração do usuário dos jobs no TAX ONE → descrição atualizada.
  - VERO "URGENTE - DFe - Divergência de status de cancelamento de NFS-e entre NG, Prefeitura e DFe" (2 e-mails da Vero 10:54/10:56 + Suporte 10:59 direcionando ao Marcelo Garcia; 8 RPS canceladas na Prefeitura/NG seguem autorizadas no DFe; filial Conselheiro Lafaiete) → criada **34313896** na triagem (VERO tem 2 contratos; CF, Flávia, sem estimativa). Teams "Ticket aguardando triagem" (HTTP 202).
  - Sem apontamentos novos (total 74). **Último e-mail processado: 2026-12-28T13:59:52Z**
- 28/12/2026 12:05 (BRT): 6 e-mails:
  - VERO "NFS-e com 15 dígitos em Conselheiro Lafaiete" (34311088, triagem): 5 e-mails (e45 envia exemplos de RPS/NFS-e; Vero pede a SAFX gerada; e45 informa que o NG não consegue gerar o arquivo com 15 dígitos; Vero pede ao Marcelo levar à Thomson; Marcelo 12:00 propõe incluir o número no campo 282 NUM_DOCFIS_SERV da SAFX07 e 12 dígitos nos demais) → descrição atualizada.
  - ENVU "Resultado Teste D365 em Autonboard v2.0.72.8" (encaminhado pela Gabriela 11:41; cliente pergunta se o teste foi positivo e sem ajustes manuais) → criada **34314109** na triagem (ENVU tem 2 contratos; CF, Flávia, sem estimativa). Teams "Ticket aguardando triagem" (HTTP 202).
  - Etapa 3: 11 apontamentos novos da Gabriela (total 74 → 85); 9 espelhados (ver mapa; 8 em ENVU CF 34115120 e 1 em Loja Elétrica CF 34091492). Pendentes: 1h ENVU 07/12 (sem horário livre) e 2h ENVU Aditivo (pasta 6817310 sem atividade de saldo).
  - **Último e-mail processado: 2026-12-28T15:00:46Z**
- 28/12/2026 13:05 (BRT): sem e-mails novos.
  - Triagem: a Flávia moveu 34311088, 34313312 e 34313896 para VERO DF-E "09- Dezembro / 26" (6811472) com estimativas manuais (4h CF, 1h CF, 4h CT) - mantidas; saldo CF-DFe 48h - 25h reservadas = 23h livres; 34313896 é CT e a pasta não tem saldo CT. 34311089 (AVIVA Certificado digital) foi para AVIVA BPO CARGAS 6811197 sem tipo/estimativa → Etapa 2: CF-TAX ONE 44h - 39h = 5h livres → estimativa 2h e datas 01-31/12. 34314109 (ENVU Autonboard, criada às 12:05) não existe mais no Artia (excluída manualmente). Restam na triagem 34159985 e 34294675.
  - Etapa 3: 19 apontamentos novos (total 103): Gabriela 17 (Logicalis 12, CEREAL 3, ENVU 2) e Flávia 2 (VERO). 17 espelhos criados (ver mapa). Pendentes: Logicalis 3,5h (1,5h por limite do estimado na CF 34088472; 2h sem horário livre em 07/12 e 11/12) e CEREAL 0,5h (03/12).
  - **Último e-mail processado: 2026-12-28T15:00:46Z** (sem alteração)
- 28/12/2026 14:05 (BRT): sem e-mails novos; triagem inalterada (34159985, 34294675).
  - Etapa 3: 18 apontamentos novos da Gabriela (total 121). 9 espelhados: CEREAL 7,5h em CF-TAX ONE 34088683 e Loja Elétrica 4h em CF 34091492. 29522361 é o relançamento de 29521968 (excluído), que já estava espelhado. Pendentes: Logicalis 6,5h (limite do estimado na CF 34088472) e EY 0,5h (03/12 lotado).
  - **Último e-mail processado: 2026-12-28T15:00:46Z** (sem alteração)
- 28/12/2026 15:05 (BRT): sem e-mails novos; triagem inalterada (34159985, 34294675).
  - Etapa 3: 23 apontamentos novos da Flávia (total 144). 20 são em "Atividades Internas" (projeto interno; não espelhados). 1h AVIVA espelhada em GS 34087182. Pendentes 1h (AVIVA e ALURA em 09/12, dia lotado).
  - **Último e-mail processado: 2026-12-28T15:00:46Z** (sem alteração)
- 28/12/2026 16:05 (BRT): 1 e-mail - Isabela (CAF, 15:31) "URGENTE - IE do local de Entrega" pede aprovação de notas → acrescentado à 34239042 (mesmo título, CAF DFe 6830102; sem Teams). Triagem inalterada.
  - Etapa 3: 17 apontamentos novos da Flávia (total 161): 13 na CAF DFe (7h, PENDENTES - sem saldo) e 4 internos (não espelhados).
  - **Último e-mail processado: 2026-12-28T18:31:55Z**
- 28/12/2026 17:05 (BRT): 1 e-mail - Suporte J2R (16:11) em "URGENTE - IE do local de Entrega" (NF 2 aprovada; NF 3 com erro de valor do produto a avaliar) → descrição da 34239042 atualizada (sem Teams). Triagem inalterada. Etapa 3: nenhum apontamento novo (total 161). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 28/12/2026 18:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 28/12/2026 19:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 28/12/2026 20:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 28/12/2026 21:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 28/12/2026 22:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 28/12/2026 23:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 28/12/2026 23:30 (BRT) - Resumo diário: Teams HTTP 202; e-mail pendente (o envio ficou aguardando aprovação e a sessão foi reiniciada antes da resposta; não enviado).
- 29/12/2026 00:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 29/12/2026 01:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 29/12/2026 02:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 29/12/2026 03:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 29/12/2026 04:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 29/12/2026 05:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 29/12/2026 06:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 29/12/2026 07:05 (BRT): nada novo (sem e-mails após 19:11:27Z; apontamentos 161; triagem inalterada). **Último e-mail processado: 2026-12-28T19:11:27Z**
- 29/12/2026 08:05 (BRT): 3 e-mails ignorados (automáticos): relatórios Pierre Fabre da própria caixa suporte@ ("Arquivos recebidos em 29/12/2026 - 160 XML e 2 template(s)" e "[PRD] Status 29/12/2026 - ATENCAO", 3 avisos - não é mais ERRO) e resposta automática do Roger (ausente de 28/12 a 08/01; urgências com Talita, Carlos ou Flávia - atenção: Roger é o responsável pela 34294675 Saertex na triagem). Apontamentos 161 (sem novos); triagem inalterada. **Último e-mail processado: 2026-12-29T10:30:14Z**
- 29/12/2026 09:05 (BRT): 2 e-mails:
  - CAF "IE do local de Entrega" (Isabela 08:37, novo pedido de aprovação de notas) → acrescentado à 34243642 (mesmo título; sem Teams).
  - Logicalis "Cronograma - Agendamento de Jobs OBTI /MSAFX/" (Deocleciano 08:17 pede ao Lucas/Numen a troca de todos os jobs restantes para o usuário de job; há job agendado até 31.01.2031) → acrescentado à 34155298.
  - Etapa 3: 14 apontamentos novos da Flávia (total 175): 6 em "Cereal - Gestão de atividades" (34318106, 4h) → 1h espelhada em CEREAL GS 34088685 (29525477/29525478), 3h pendentes (dias lotados); 8 na CAF DFe (5,5h) pendentes (sem saldo). Dia 02/12 agora lotado para o usuário da integração.
  - Triagem inalterada. **Último e-mail processado: 2026-12-29T11:38:13Z**
- 29/12/2026 10:05 (BRT): 1 e-mail - Welder (10:01) responde à Isabela/CAF em "IE do local de Entrega" (nota com rejeição 629, pede verificação) → acrescentado à 34243642 (sem Teams). Sem apontamentos novos (175). Triagem inalterada. **Último e-mail processado: 2026-12-29T13:01:30Z**
- 29/12/2026 11:05 (BRT): 2 e-mails:
  - DECOLAR: Andrés González (11:01) "Taboão da Serra (IBGE 3552809) - Rejeição Reg60_RTC.MunCIbgeIBS..." (município de incidência do IBS vazio nos RPS da loja Taboão; 4 perguntas) → criada 34319126 na pasta "08- Dezembro / 26" (CF, Flávia, 2h; saldo CF-DFe 42h - 26h reservadas = 16h → 14h livres); Teams 202. Dados do tomador (nome/CPF) não copiados.
  - CAF "IE do local de Entrega": Isabela (10:05) confirma que a nota foi aprovada → acrescentado à 34243642 (sem Teams).
  - Etapa 3: 1 apontamento novo da Flávia (29526316, CAF DFe 0,5h) → PENDENTE (sem saldo). Total 176. CAF DFe pendente acumulado: 13h.
  - Triagem: 34159985 e 34294675 (Saertex agora com início real 29/12 e 100%). **Último e-mail processado: 2026-12-29T14:02:08Z**
- 29/12/2026 (decisão do usuário): nova regra na Etapa 1 - e-mail de conversa cujo chamado está encerrado gera chamado novo "(novo - DD/MM)" vinculado ao antigo (o antigo não é reaberto); agradecimentos após o encerramento só são registrados no histórico. Vale a partir da execução de 12:05. Também enviada por e-mail a varredura dos 72 chamados em aberto (21 parecem resolvidos, 20 sem retorno do cliente, 5 aguardando cliente, 23 aguardando J2R, 3 sem informação); nada alterado no Artia.
- 29/12/2026 12:05 (BRT): 2 e-mails:
  - EY: Flávia (11:36) encaminhou "Carga SAFX01 TaxOne - Novembro/26" (Gisele Melo/EY, 10:32: cargas SAFX01 de nov/26 das empresas BR02 a BR07 no SharePoint, pede importação no TaxOne) → criada 34319349 na triagem (EY tem vários contratos; CF, Flávia, sem estimativa; relacionada a 34155299 Outubro/26); Teams 202.
  - VERO "URGENTE - DFe - Divergência de status de cancelamento de NFS-e..." (Brenda 11:23: verificar também o RPS 18, série de teste, a cancelar) → acrescentado à 34313896 (sem Teams).
  - Etapa 3: 10 apontamentos novos (total 186): Lucimara 8 na AVIVA (14h) → PENDENTES (dias 01, 02 e 09/12 lotados); Welder 2 na CAF DFe (3h) → PENDENTES (sem saldo; CAF acumulado 16h).
  - Triagem: 34159985, 34294675, 34319349. **Último e-mail processado: 2026-12-29T14:36:44Z**
- 29/12/2026 13:05 (BRT): 7 e-mails:
  - PALLADIUM: Flávia (12:50) registrou "Palladium - Erro FromTo / TaxOne" (solicitante Marivaldo) → criada 34319372 na pasta 6822836 (CF, sem estimativa: saldo CF ~0,5h livre); Teams 202.
  - Logicalis "CRIAÇÃO CALENDÁRIO - MIT" (Giulia Zaninete 12:11) → criada 34319373 na triagem (2 contratos); Teams 202.
  - VERO: Marcelo Garcia (12:39) pede contato com a Prefeitura → acrescentado à 34313896.
  - Lucimara reencaminhou 3 conversas antigas: "Apuração retenções - Registro F600" (ALURA) → acrescentada a mensagem de 03/12 à 33872099; "EFD CONTRIBUIÇÕES CTRQ 102026" (AVIVA) → conteúdo já constava na 34173477, nada alterado; "Livro de entradas CTRQ 11-2026" (AVIVA, envio da Lucimara de 18/12, sem e-mail do cliente) → não criada atividade.
  - Ignorado: notificação automática Thomson Reuters.
  - Etapa 3: 4 apontamentos novos (total 190): Lucimara AVIVA 29526760 → espelho parcial 29527050 (1,5h) + 0,5h PENDENTE; 29526785 e 29526792 (6h) PENDENTES; Gabriela Logicalis 29526835 (0,5h) PENDENTE (limite CF).
  - Triagem: 34159985, 34294675, 34319349, 34319373. **Último e-mail processado: 2026-12-29T15:50:47Z**
- 29/12/2026 14:05 (BRT): 1 e-mail - VERO (Brenda 13:41: o cancelamento da filial já não ocorre, há chamado na Thomson; não conseguem cancelar manualmente no DFe nem consultar na Prefeitura) → acrescentado à 34313896 (sem Teams). Etapa 3: 11 apontamentos novos da Flávia (total 201) - nenhum espelhado: 2h GS (VERO, ENVU, Loja Elétrica) pendentes por dias lotados; EY 0,5h, SKY 0,5h e CAF 2h sem saldo; 3h em atividade interna (6767786) não espelhadas. Triagem: 34159985, 34294675, 34319349, 34319373. **Último e-mail processado: 2026-12-29T16:42:04Z**
- 29/12/2026 15:05 (BRT): 2 e-mails:
  - DECOLAR "RTC Brasil | Destaque alíquotas de IBS e CBS - 01/01/2027" (Joadeson Barros 15:01: alinhamento para emitir documentos com as novas alíquotas de CBS/IBS a partir de 01/01/2027) → criada 34319588 na pasta 6811165 (CF, 2h); Teams 202.
  - EY "Carga SAFX01 TaxOne - Novembro/26": Gabriela (14:15) informou dados importados → acrescentado à 34319349.
  - Triagem: a Flávia moveu 34319349 (EY 6812767, est. 3h) e 34319373 (Logicalis 6811442, est. 2h) - estimativas manuais mantidas. Restam 34159985 e 34294675.
  - Etapa 3: lote de 103 apontamentos retroativos da Flávia (29527302-29527481, 68h; total 304): 10h espelhadas em 15 lançamentos (VERO GS-DFe 2,5h, CAF Dez/26 GS 2,5h, EY GS 2h, Logicalis GS 2h, ALURA 0,5h, DECOLAR 0,5h); 27,5h PENDENTES (15,5h por dias lotados 03, 07-11, 14, 15/12; 12h sem saldo); 30,5h não espelhadas (17h internas; 13,5h lançadas direto em atividades de saldo, inclusive GS da raiz dos contratos Logicalis 34070726, VERO Tax One 34070779, ENVU 34070846).
  - Descobertas: EY tem GS 34094063 (8h, pasta 6812767) e Logicalis GS 34088475 (6h, pasta 6811442) - não constavam na lista de saldos; Sucafina GS 34070851 encerrada; o usuário da integração tem apontamento em outro grupo em 28/12 (verificar conflitos sem filtrar grupo). **Último e-mail processado: 2026-12-29T18:02:12Z**
- 29/12/2026 16:05 (BRT): 5 e-mails:
  - VERO "Validação técnica - Prefixo NFS na chave de acesso da NFS-e" (Brenda 15:20 + ack do Suporte 15:30): NG pede validação para gravar só os 50 dígitos da chave sem o prefixo NFS (2.845 notas) → criada 34319810 na triagem (2 contratos); Teams 202.
  - Logicalis "Gerar o MIT no TAX ONE" (Jaqueline Fonseca 16:00) → criada 34319811 na triagem; Teams 202.
  - EY "RE: Carga SAFX01 TaxOne - Novembro/26": Gisele confirmou dados conferidos → acrescentado à 34319349.
  - Saertex "SAERTEX - desativar recepção de notas": convite de reunião Teams da Flávia (mesma conversa do AJUDA URGENTE) → acrescentado à 34294675 (sem link/senha/IP).
  - Etapa 2: sem movimentações novas da triagem. Etapa 3: nenhum apontamento novo (total 304). **Último e-mail processado: 2026-12-29T19:01:05Z**
- 29/12/2026 17:05 (BRT): 3 e-mails, todos de conversas existentes:
  - DECOLAR "Re: RTC Brasil | Destaque alíquotas de IBS e CBS": Guillermo Ruiz (16:15) incluiu Homero Pina; Giovanna Stiefano (16:31) incluiu Carlos Amorim → acrescentado à 34319588.
  - Logicalis "RES: Gerar o MIT no TAX ONE": Lucimara (16:50) enviou o arquivo da MIT para validação → acrescentado à 34319811.
  - Triagem: 34319810 (VERO NFS-e) com responsável Marcelo, ainda na triagem. Etapa 2: sem movimentações novas.
  - Etapa 3: 3 apontamentos novos da Flávia (total 307): 1h espelhada em PALLADIUM GS 34145506 (29528549, 29528550); 0,5h PENDENTE (triagem). **Último e-mail processado: 2026-12-29T19:50:57Z**
- 29/12/2026 18:05 (BRT): 2 e-mails de conversas existentes:
  - DECOLAR "RE: RTC Brasil | Destaque alíquotas de IBS e CBS": Marcelo (17:49) explicou o cenário por município (valores fixos no código em SP, SBC, Jundiaí, S. Caetano, Sto André e Guarulhos) e pediu as novas alíquotas → acrescentado à 34319588 (Flávia ajustou: responsável Marcelo, estimativa 3h, severidade Alta - mantido).
  - Logicalis "RES: Gerar o MIT no TAX ONE": Lucimara (17:16) reenviou o arquivo correto (json) → acrescentado à 34319811.
  - Etapa 2: sem movimentações da triagem (4 chamados). Etapa 3: 3 apontamentos novos do Marcelo (CT, DECOLAR, 8h) → PENDENTES (sem saldo CT). Total 310. **Último e-mail processado: 2026-12-29T20:49:47Z**
- 29/12/2026 19:05 (BRT): 3 e-mails:
  - AVIVA "ERRO INTEGRAÇÃO NFCE TRACKER" (Maria de Sousa Alves 18:30): 8.407 NFC-e de 01 a 27/12 não integradas ao Tracker (Thermas 7.962, Filial SP 19, Sauípe 426) → criada 34320285 na triagem (AVIVA tem 2 contratos); Teams 202.
  - Logicalis "RES: Gerar o MIT no TAX ONE": Lucimara (18:10) enviou os arquivos das empresas 002 e 004 → acrescentado à 34319811.
  - ALURA "ENC: Dúvida sobre carregamento de notas fiscais de compra - PM3": Lucimara reencaminhou à caixa suporte o histórico antigo (03/12), sem e-mail novo do cliente; atividade 34133968 já encerrada → apenas registrado.
  - Etapa 2: sem movimentações da triagem (5 chamados). Etapa 3: 4 apontamentos novos (total 314): Lucimara ALURA 1h espelhada (29529533), 3h PENDENTES (03/12 lotado); Marcelo CT VERO 2h PENDENTES. **Último e-mail processado: 2026-12-29T21:56:06Z**
- 29/12/2026 20:05 (BRT): sem e-mails novos. Triagem manual da Flávia (estimativas manuais mantidas): 34319810 → VERO DF-E 6811472 (CF 3h, Marcelo); 34319811 → Logicalis dez 6811442 (CF 2h, Lucimara); 34320285 → AVIVA 6811197 (CT 3h, Lucimara). Triagem: 34159985 e 34294675. Etapa 3: 6 apontamentos novos (total 320) - nenhum espelhado: Lucimara ALURA 1h pendente (07/12 e 09/12 lotados), Sonaca/Alestis 1,5h sem saldo; Marcelo CT VERO 7,5h pendentes. **Último e-mail processado: 2026-12-29T21:56:06Z**
- 29/12/2026 21:05 (BRT): 2 e-mails - Lucimara reencaminhou à caixa suporte históricos antigos ("ENC: VSTP - DUVIDA INSS" de 08/12 e "ENC: EFD CONTRIBUIÇÕES CTRQ 102026" de 10/12), sem e-mail novo do cliente; conteúdo já consta em 34156731 e 34173477 → apenas registrado. Triagem sem mudanças (34159985, 34294675). Etapa 3: 2 apontamentos novos (total 322): Lucimara PALLADIUM 1h espelhada (29529702); Marcelo CT VERO 2h pendentes. **Último e-mail processado: 2026-12-29T23:14:18Z**
- 29/12/2026 22:05 (BRT): sem e-mails novos. Triagem sem mudanças (34159985, 34294675). Etapa 3: 12 apontamentos novos da Lucimara (total 334) - nenhum espelhado: Logicalis 2h pendentes (limite de estimativa da CF 34088472), Loja Elétrica 2h pendentes (11/12 lotado), Alestis/Sonaca 10,5h e FIAP implantação 2,5h sem saldo. **Último e-mail processado: 2026-12-29T23:14:18Z**
- 29/12/2026 23:05 (BRT): sem e-mails novos. Triagem sem mudanças (34159985, 34294675). Etapa 3: 6 apontamentos novos da Lucimara (total 340) - nenhum espelhado: AVIVA 2h, Loja Elétrica 0,5h e ALURA 0,5h pendentes (dias lotados); Sonaca 0,5h e FIAP 0,5h sem saldo. **Último e-mail processado: 2026-12-29T23:14:18Z**
- 29/12/2026 23:30 (BRT) - Resumo diário: Teams HTTP 202; e-mail **pendente** (conector com Mail.Send, mas a aprovação do envio ficou sem resposta e a sessão foi reiniciada - não enviado).
- 30/12/2026 00:05 (BRT): nada novo (sem e-mails após 23:14:18Z; apontamentos 340; triagem inalterada). **Último e-mail processado: 2026-12-29T23:14:18Z**
- 30/12/2026 01:05 (BRT): nada novo (sem e-mails após 23:14:18Z; apontamentos 340; triagem inalterada). **Último e-mail processado: 2026-12-29T23:14:18Z**
- 30/12/2026 02:05 (BRT): nada novo (sem e-mails após 23:14:18Z; apontamentos 340; triagem inalterada). **Último e-mail processado: 2026-12-29T23:14:18Z**
- 30/12/2026 03:05 (BRT): nada novo (sem e-mails após 23:14:18Z; apontamentos 340; triagem inalterada). **Último e-mail processado: 2026-12-29T23:14:18Z**
- 30/12/2026 04:05 (BRT): nada novo (sem e-mails após 23:14:18Z; apontamentos 340; triagem inalterada). **Último e-mail processado: 2026-12-29T23:14:18Z**
- 30/12/2026 05:05 (BRT): nada novo (sem e-mails após 23:14:18Z; apontamentos 340; triagem inalterada). **Último e-mail processado: 2026-12-29T23:14:18Z**
- 30/12/2026 06:05 (BRT): nada novo (sem e-mails após 23:14:18Z; apontamentos 340; triagem inalterada). **Último e-mail processado: 2026-12-29T23:14:18Z**
- 30/12/2026 07:05 (BRT): nada novo (sem e-mails após 23:14:18Z; apontamentos 340; triagem inalterada). **Último e-mail processado: 2026-12-29T23:14:18Z**
- 30/12/2026 08:05 (BRT): 2 e-mails automáticos Pierre Fabre (arquivos recebidos e status PRD de 30/12) ignorados por regra; apontamentos 340; triagem inalterada. **Último e-mail processado: 2026-12-30T10:30:11Z**
- 30/12/2026 09:05 (BRT): nada novo (sem e-mails após 10:30:11Z; apontamentos 340; triagem inalterada). **Último e-mail processado: 2026-12-30T10:30:11Z**
- 30/12/2026 10:05 (BRT): sem e-mails novos. Etapa 3: 1 apontamento novo da Flávia 29530773 (21/12 11:30-12:00, 0,5h) na atividade manual 34320662 "AJUDA URGENTE - desativar recepção de notas" (Saertex, pasta nova 6863206, estimativa manual 2h, Processo triagem? = Não) - NÃO espelhado (pasta sem atividade de saldo mapeada). Obs.: a 34294675 da triagem é a mesma conversa (possível duplicidade - cabe à Flávia decidir; rotina não altera). Apontamentos 341; triagem inalterada. **Último e-mail processado: 2026-12-30T10:30:11Z**
- 30/12/2026 11:05 (BRT): 8 e-mails. Criada na triagem 34321099 "NFS-e - E1235 - Falha no esquema XML do DF-e - Filial Valparaíso de Goiás - RPS 220839" (VERO; card Teams de triagem 202). Descrições atualizadas: 34313896, 34319810, 34311088 (cobranças de retorno do cliente). Só registrados: ENC "Aviva | Certificado digital" (já na 34311089), ENC "VSTP - DUVIDA INSS" (já na 34156731), "EFD Contribuições 11-2026" (interno, sem e-mail de cliente). Flávia moveu a 34294675 (Saertex) da triagem para a pasta 6863206 (estimativa manual 2h) - preservado. Etapa 3: 3 espelhamentos (1,5h; ver mapa) e 4 apontamentos Saertex não espelhados. Apontamentos 347. **Último e-mail processado: 2026-12-30T13:55:13Z**
- 30/12/2026 12:05 (BRT): 3 e-mails, todos em conversas abertas da VERO: 34319810 (resposta do Suporte - caso em análise técnica) e 34313896 (pedido do histórico do chamado Thomson e resposta do cliente: a lista só traz as notas com problema; pede acionar a Thomson para regularizar status via banco). Etapa 3: 29531532 espelhado em GS-DFe 34088530 (29531808, 30/12 11:00 0,5h). Apontamentos 348; triagem: 34159985 e 34321099. **Último e-mail processado: 2026-12-30T14:35:35Z**
- 30/12/2026 13:05 (BRT): 1 e-mail - DECOLAR 34319588 "RTC Brasil | Destaque alíquotas de IBS e CBS" atualizada (cliente pergunta sobre responsabilidade do destaque quando o layout da prefeitura não tem campos, possível impacto no faturamento com a customização Oracle, e informa as novas alíquotas em imagem). Etapa 3: sem apontamentos novos (348). Triagem: 34159985 e 34321099. **Último e-mail processado: 2026-12-30T15:14:23Z**
- 30/12/2026 14:05 (BRT): 4 e-mails em conversas abertas: DECOLAR 34319588 (resposta do Marcelo: prefeitura responsável pelo destaque quando o layout não tem campos; customização Oracle ainda não reflete na package; pede XML de teste emitido na prefeitura; ajuste dificilmente pronto antes de 01/01/2027) e VERO 34321099 (causa confirmada: CST e cClassTrib não preenchidos; cliente deve preencher e reenviar). Flávia moveu a 34321099 da triagem para VERO DF-E 6811472 (estimativa manual 2,5h) - preservado. Etapa 3: 6 apontamentos novos (348→354): 3 espelhados (2h; ver mapa), 2 ALURA PENDENTES (1h; dias lotados), 1 interno. Triagem: só 34159985. **Último e-mail processado: 2026-12-30T17:01:13Z**
- 30/12/2026 15:05 (BRT): 3 e-mails: AVIVA 34320285 "ERRO INTEGRAÇÃO NFCE TRACKER" (Lucimara: encaminhado ao time técnico) e VERO 34313896 (Marcelo: novo chamado na Thomson #214588) atualizadas; agradecimento do cliente na 34321099 só registrado. Etapa 3: 3 apontamentos novos (354→357): 2 espelhados (1h; ver mapa), 1 CT da VERO DF-E PENDENTE (2h, sem saldo CT). Triagem: só 34159985. **Último e-mail processado: 2026-12-30T17:50:22Z**
- 30/12/2026 16:05 (BRT): 1 e-mail interno (ENC de comunicado geral J2R) ignorado por regra. Etapa 3: 3 apontamentos novos da Gabriela (357→360): 2 espelhados (CEREAL 1,5h e EY 3h, ambos deslocados), 1 Logicalis PENDENTE (0,5h, limite de esforço excedido em CF 34088472). Triagem: só 34159985. **Último e-mail processado: 2026-12-30T18:19:22Z**
- 30/12/2026 17:05 (BRT): 3 e-mails. Criada na triagem 34322288 "ENVU - Ajustes nos erros da EFD-Contribuições - Competência 11/2026" (ENVU com 2 contratos; Teams triagem enviado, 202). Atualizada 34311088 (Vero NFS-e 15 dígitos: retorno da e45 propondo RPS no NUM_DOCFIS + campo 282, esforço NG 16h, aguarda definição J2R/Fiscal Vero). Etapa 3: 2 apontamentos novos (360→362), ambos em atividade interna 34322154 (pasta 6835232) → não espelhados. Triagem: 34159985 e 34322288. **Último e-mail processado: 2026-12-30T19:41:19Z**
- 30/12/2026 18:05 (BRT): nenhum e-mail novo. Flávia moveu 34322288 (ENVU EFD-Contribuições) da triagem para ENVU "02 - Dezembro / 26" 6817312 com estimativa manual de 6h (preservada). Etapa 3: 3 apontamentos novos da Lucimara (o 29529757 de 03/12, antes PENDENTE, foi excluído por ela e relançado como 29534907 em 01/12): AVIVA 3h PENDENTE (01/12 lotado), FIAP implantação e interno não espelhados. Triagem: só 34159985. **Último e-mail processado: 2026-12-30T19:41:19Z**
- 30/12/2026 19:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 30/12/2026 20:05 (BRT): sem e-mails novos. Etapa 3: 5 apontamentos novos da Gabriela (363→368): ENVU 34322288 → CF 34115120 (3,5h espelhadas deslocadas; 0,5h PENDENTE), CEREAL → CF-TAX ONE 34088683 (0,5h espelhada em 29/12; 2,5h de 30/12 PENDENTES - dia lotado). Triagem: só 34159985. **Último e-mail processado: 2026-12-30T19:41:19Z**
- 30/12/2026 21:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 30/12/2026 22:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 30/12/2026 23:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 30/12/2026 23:30 (BRT) - Resumo diário: Teams HTTP 202; e-mail **pendente** (conector com Mail.Send, mas a aprovação do envio ficou sem resposta e a sessão foi reiniciada - não enviado).
- 31/12/2026 00:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 31/12/2026 01:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 31/12/2026 02:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 31/12/2026 03:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 31/12/2026 04:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 31/12/2026 05:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 31/12/2026 06:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 31/12/2026 07:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem só 34159985). **Último e-mail processado: 2026-12-30T19:41:19Z**
- 31/12/2026 08:05 (BRT): 3 e-mails automáticos Pierre Fabre (arquivos recebidos, status PRD de 31/12 e resposta automática de ausência) ignorados por regra; sem apontamentos novos (368); triagem só 34159985. **Último e-mail processado: 2026-12-31T10:30:31Z**
- 31/12/2026 09:05 (BRT): 1 e-mail. Cliente AVIVA cobrou retorno na conversa "ERRO INTEGRAÇÃO NFCE TRACKER", cujo chamado 34320285 foi encerrado em 30/12 → criada na triagem 34323111 "ERRO INTEGRAÇÃO NFCE TRACKER (novo - 31/12)" vinculada ao antigo (AVIVA com 2 contratos; Teams triagem enviado, 202). Sem apontamentos novos (368). Triagem: 34159985 e 34323111. **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 10:05 (BRT): nada novo (sem e-mails, sem apontamentos novos; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 11:05 (BRT): sem e-mails novos. Etapa 3: 2 apontamentos novos do Marcelo Garcia (368→370) em VERO DF-E 34313896 (30/12, 3h) → PENDENTES (VERO DF-E sem saldo CT). Triagem: 34159985 e 34323111. **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 12:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 370; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 13:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 370; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 14:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 370; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 15:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 370; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 16:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 370; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 17:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 370; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 18:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 370; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 19:05 (BRT): sem e-mails novos. Etapa 3: 1 apontamento novo (370→371) do Welder em atividade interna 34322154 (pasta 6835232) → não espelhado. Triagem: 34159985 e 34323111. **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 20:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 371; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 21:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 371; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 22:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 371; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 23:05 (BRT): sem e-mails novos. Etapa 3: 18 apontamentos novos (371→389) do Deocleciano (ABAP): Logicalis 34155298 (16, 10h) → 2,5h espelhadas em ABAP 34088473 (29539306-29539309; saldo ABAP esgotado, 4h/4h) e 7,5h PENDENTES; Loja Elétrica 34133949 (2, 5h) → PENDENTES (sem saldo ABAP). Triagem: 34159985 e 34323111. **Último e-mail processado: 2026-12-31T11:33:16Z**
- 31/12/2026 23:30 (BRT): Resumo diário 31/12: Teams HTTP 202; e-mail pendente (aguardando aprovação do usuário, como os de 24, 25, 28, 29 e 30/12).
- 01/01/2027 00:05 (BRT): sem e-mails novos. Etapa 3: 6 apontamentos novos (389→395) do Deocleciano (ABAP) em CEREAL 34155988 (17h) → 3,5h espelhadas em ABAP 34088684 (29539346-29539348); 13,5h PENDENTES (01, 03, 08, 09 e 22/12 lotados). Triagem: 34159985 e 34323111. **Último e-mail processado: 2026-12-31T11:33:16Z**
- 01/01/2027 01:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 395; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 01/01/2027 02:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 395; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 01/01/2027 03:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 395; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 01/01/2027 04:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 395; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 01/01/2027 05:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 395; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 01/01/2027 06:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 395; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 01/01/2027 07:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 395; triagem 34159985 e 34323111). **Último e-mail processado: 2026-12-31T11:33:16Z**
- 01/01/2027 08:05 (BRT): 2 e-mails automáticos Pierre Fabre (arquivos recebidos e status PRD de 01/01) ignorados por regra; sem apontamentos novos (395); triagem 34159985 e 34323111. **Último e-mail processado: 2027-01-01T10:30:19Z**
- 01/01/2027 09:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 395; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T10:30:19Z**
- 01/01/2027 10:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 395; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T10:30:19Z**
- 01/01/2027 11:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 395; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T10:30:19Z**
- 01/01/2027 12:05 (BRT): 1 e-mail: Lucimara reencaminhou à caixa (12:04, sem texto novo) o e-mail de 11/12 de PALLADIUM "REINF - INSS", já registrado na atividade aberta 34181665 → sem alteração. Etapa 3: 3 apontamentos novos da Lucimara (395→398): AVIVA 34133970 (01/12 2h) → PENDENTE (01/12 lotado); 2 em FIAP implantação → não espelhados. Triagem: 34159985 e 34323111. **Último e-mail processado: 2027-01-01T15:04:37Z**
- 01/01/2027 13:05 (BRT): 3 e-mails - Lucimara reencaminhou à caixa, sem texto novo, conversas já registradas: "REINF - INSS" (PALLADIUM 34181665), "ERRO INTEGRAÇÃO NFCE TRACKER" (AVIVA 34320285, que foi reaberta como Pendente em 01/01 12:50; a continuação 34323111 segue na triagem) e "VALOR ERRADO NO SPED FISCAL - SAIDA" (CEREAL 34211641) → sem alteração. Etapa 3: 2 apontamentos novos da Lucimara (398→400), ambos PENDENTES: AVIVA 34320285 (30/12 2h; 30/12 lotado) e CAF DFe (03/12 0,5h; sem saldo). Triagem: 34159985 e 34323111. **Último e-mail processado: 2027-01-01T15:46:49Z**
- 01/01/2027 14:05 (BRT): 3 e-mails - Lucimara reencaminhou à caixa, sem texto novo, conversas antigas já avaliadas e ignoradas antes: "Livro de entradas CTRQ 11-2026" (AVIVA, envio da J2R de 18/12, sem e-mail do cliente), "EFD ICMS IPI 11-2026" (Sonaca, envio do arquivo em 17/12; a mensagem da cliente citada não tem texto) e "[FIAP] EFD Contribuições" (última mensagem é a cobrança da J2R de 09/12; as mensagens do cliente citadas são de 13 e 16/11, antes do início da rotina, e o assunto parece ser da implantação FIAP 6863136) → nenhuma atividade criada; FIAP fica para decisão da Flávia/usuário. Sem apontamentos novos (400). Triagem: 34159985 e 34323111. **Último e-mail processado: 2027-01-01T16:12:52Z**
- 01/01/2027 15:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 400; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T16:12:52Z**
- 01/01/2027 16:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 400; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T16:12:52Z**
- 01/01/2027 17:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 400; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T16:12:52Z**
- 01/01/2027 18:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 400; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T16:12:52Z**
- 01/01/2027 19:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 400; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T16:12:52Z**
- 01/01/2027 20:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 400; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T16:12:52Z**
- 01/01/2027 21:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 400; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T16:12:52Z**
- 01/01/2027 22:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 400; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T16:12:52Z**
- 01/01/2027 23:05 (BRT): nada novo (sem e-mails, sem apontamentos novos - 400; triagem 34159985 e 34323111). **Último e-mail processado: 2027-01-01T16:12:52Z**
- 01/01/2027 23:30 (BRT): Resumo diário: Teams HTTP 202; e-mail pendente (aguardando aprovação do usuário para envio, como nos dias anteriores).
