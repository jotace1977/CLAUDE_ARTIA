# Rotina HubSpot → Artia: projetos dos negócios "Fechado ganho"

Especificação operacional da rotina que roda **todo dia às 07h47 e às 12h47 (horário de Brasília)** e cria no Artia
um projeto para cada novo negócio ganho no HubSpot. Esta é a fonte de verdade da rotina: a sessão agendada
lê este arquivo e executa os passos abaixo.

## Referências

**HubSpot (portal 48517337)**
- Pipeline "Pipeline de vendas" = `default`. Etapa "Fechado ganho" = `dealstage = closedlost`
  (o id interno é `closedlost`, mas o rótulo no portal é "Fechado ganho"; "Fechado perdido" é `1006939286`).
- Data de entrada na etapa: `hs_v2_date_entered_closedlost`.
- **Corte:** só considerar negócios com `hs_v2_date_entered_closedlost >= 2026-11-16`.

| Campo (rótulo) | Propriedade | Objeto |
|---|---|---|
| Título do negócio | `dealname` | negócio |
| Oferta (Serviço ou Produto) | `oferta__produto_` | negócio |
| Tipo (aba financeira) | `tipo__sugar_` (BPO, Subscrição, Suporte, Time Material, Turn Key) | negócio |
| Nº Proposta J2R | `no_proposta_j2r` | negócio |
| Nº Oportunidade Thomson | `no_oportunidade__planilha_` | negócio |
| Data início contrato | `data_inicio_contrato_suporte_bpo_outsourcing` | negócio |
| Data final do contrato | `data_final_do_contrato_suporte_bpo_outsourcing` | negócio |
| Valor | `amount` | negócio |
| Data de fechamento | `closedate` | negócio |
| Tanque (Horas Projetadas) | `tanque` | negócio |
| CF1 / CF2 - Consultor Funcional | `cf1__consultor_funcional` / `cf2__consultor_funcional` | negócio |
| CT - Consultor Técnico TAX One | `ct__consultor_tecnico_tax_one` | negócio |
| CTA - Consultor Técnico ABAP | `cta__consultor_tecnico_abap` | negócio |
| GP - Gerente de Projetos | `gp__gerente_de_projetos` | negócio |
| GS - Gerente de Serviços | `gs__gerente_de_servicos` | negócio |
| DEV - Desenvolvedor Java | `desenvolvedor_java` | negócio |
| Gerente do Projeto (nome, texto livre) | `gerente_do_projeto` | negócio |
| Empresa Emissora NFS-e (J2R Consultoria / Ekemona) | `empresa_emissora_nfs_e` | negócio |
| Número Pedido de Compras (PO) | `numero_pedido_de_compras` | negócio |
| Juarez Loures (Diretor Comercial) — e-mail | juarez.loures@j2rconsultoria.com.br | Microsoft 365 |
| Vendedor (proprietário) | `hubspot_owner_id` | negócio |
| Empresa (nome) | `name` | empresa associada |
| Tipo da empresa | `type` ("Cliente base" = rótulo "Cliente base - J2R") | empresa associada |
| ERP | `erp` (empresa; se vazio, usar `erp__empresas` do negócio) | empresa associada |

**Artia (organização J2R Consultoria 165411)**

| Item | ID |
|---|---|
| Grupo "01. Projetos em Andamento" | 6671087 |
| Grupo "02. Suporte em Andamento" | 6681502 |
| Campo de projeto "ERP" (hash) | da03fcbb82650fd76644b717d47a8f6def18fde4 |
| Campo de projeto "Horas Orçadas" (hash) | 3133e13f2a120b8279b0cacf043821b47324c306 |
| Campo de projeto "Tanque de Horas?" (Sim/Não) (hash) | a255a604d540d570ce325cf12566e28484141b3c |
| Campo de projeto "Número Oportunidade SF" (numérico) (hash) | f26102744d6c4b78de1bd95be0a9a65856377d85 |

**SharePoint (site J2R, biblioteca "Documentos", conector Microsoft 365)**
- driveId: `b!VuWru_1e70OphRxiaFc32t122ToLRmNMiG2dG55JgMo6zLeNFiucRaqM5S4tb-LQ`
- Origem (comercial): `J2R Comercial/<faixa de letras>/<CLIENTE>/<PS_nnn_aaaa - …>/v1, v2, v3…`
  (pasta "J2R Comercial" = item `01DESBO2PDZW6VJ7PPKNEJIAXZOK4V4QIF`; **nunca** usar "J2R Comercial Legado").
- Destino (projetos): `J2R Projetos/<CLIENTE>/<PS_nnn_aaaa - …>/` com as subpastas do passo 10.

Tipos de projeto: TM 707853 · TK 708502 · BPO 708508 · Suporte Tax One 708505 · Suporte DFe 708506 ·
Projeto de Implantação 714182 · Alocações Outsourcing 708504 · Desenv. Fábrica Software 708503.

## Passo a passo

1. **Buscar negócios**: `pipeline = default`, `dealstage = closedlost`, `hs_v2_date_entered_closedlost >= 2026-11-16`
   (paginando até o fim). Para cada um, buscar a empresa associada (nome, `type`, `erp`).
2. **Classificar pela Oferta** (comparação sem acento e sem maiúsculas, usando `oferta__produto_`):
   - contém "suporte" ou "bpo" → **Suporte** (grupo 6681502);
   - senão, contém "implantacao" → **Projetos** (grupo 6671087);
   - senão → ignorar (ex.: Subscrição, Desenvolvimento, Assessment, Outsourcing).
3. **Duplicados** — pular o negócio se:
   - o campo **Observação** do negócio (`observacao`, card "Horas Projetadas") contém o texto `CRIADO NO ARTIA`
     (comparação sem acento/caixa) — é o primeiro filtro, conferido antes de qualquer outro; ou
   - já existe projeto no Artia (nos dois grupos) cuja descrição contém `[HubSpot deal <id>]`; ou
   - já existe projeto em qualquer um dos dois grupos cujo nome contém o mesmo Nº de proposta
     (normalizado, ex.: `PS_182_2026`); ou
   - outro negócio da mesma execução, com o mesmo Nº de proposta, já gerou projeto (ex.: os dois negócios
     PS_182_2026 da QUALICORP geram um único projeto — fica o de criação mais antiga).
4. **Pendências** (não cria, reporta e tenta de novo na próxima madrugada):
   - sem empresa associada; sem Nº de proposta;
   - grupo Suporte sem Data início ou Data final do contrato.
5. **Cliente no Artia**: procurar cliente pelo nome da empresa (sem acento/caixa; aceitar quando um nome contém o
   outro). Se não existir, criar com o nome da empresa do HubSpot.
6. **Pasta do cliente** (filha direta do grupo):
   - procurar pasta cujo nome (normalizado, sem "LTDA", "S.A.", "S/A", pontuação) contenha ou esteja contido no nome
     da empresa;
   - se a empresa **não** é "Cliente base", ou se não encontrar pasta: criar pasta com o nome da empresa.
7. **Projeto** (dentro da pasta do cliente):
   - Título: `<Nº Proposta normalizado> - <dealname>`. Nº normalizado = `PS_<número>_<ano>`; se a proposta não
     trouxer o ano, usar o ano do fechamento (ex.: `PS_091_2026 - VIVARA - Implantação DF-e Governance Plus Licença`).
   - Cliente: o cliente do passo 5. Nº do projeto: Nº de proposta normalizado.
   - Tipo de projeto (de `tipo__sugar_`): Turn Key→TK · Time Material→TM · BPO→BPO ·
     Suporte→Suporte DFe se Oferta/título contém "DF", senão Suporte Tax One · Subscrição→sem tipo.
     Se vazio: grupo Projetos→Projeto de Implantação; grupo Suporte→BPO se a Oferta contém "BPO", senão
     Suporte DFe/Suporte Tax One pela mesma regra do "DF".
   - ERP: mapear o ERP da empresa para as opções do Artia (tabela abaixo); se não houver correspondência, não preencher
     e reportar.
   - Tanque de Horas?: "Sim" se a Oferta ou o título contém "tanque de horas" ou se `tanque` > 0; senão "Não".
   - Número Oportunidade SF (vale para os dois grupos): preencher com o "Nº Oportunidade Thomson"
     (`no_oportunidade__planilha_`) **somente se ele estiver preenchido** no HubSpot; se estiver em branco, deixar o
     campo em branco no Artia (não enviar o campo). O campo do Artia é numérico: remover espaços e pontuação; se
     sobrar algo que não seja só dígitos, deixar em branco e reportar no resumo.
   - Descrição: `Criado automaticamente a partir do HubSpot. Oferta: <oferta>. [HubSpot deal <id>]`.
   - **Responsável (GP)** (vale para os dois grupos): ler `gerente_do_projeto` do negócio. Se preenchido, procurar o
     usuário na lista de usuários da organização no Artia comparando sem acento/caixa: nome igual, ou o nome do
     HubSpot contido no nome do Artia (ou vice-versa), ou o e-mail `nome.sobrenome@…` formado pelo primeiro e último
     nome. Ignorar usuários suspensos e contas genéricas (cf@, ct@, comercial@ etc.). Se houver **exatamente um**
     usuário, informar o responsável do projeto com esse usuário na criação. Se o usuário não participa do grupo
     de trabalho e o Artia recusar, criar sem responsável. Vazio, sem correspondência ou mais de um candidato:
     criar sem informar (o Artia deixa a conta da rotina, José Carlos Antunes) e reportar no resumo.
     Ex.: PS_233_2026 → "Carlos Amorim" = usuário Carlos Amorim (carlos.amorim@).
   - **Grupo Suporte**: Início estimado = Data início contrato; Término estimado = Data final do contrato.
   - **Grupo Projetos**: Horas Orçadas = CF1 + CF2 + CT + CTA + GP + GS + DEV (Desenvolvedor Java) (+ Tanque, se preenchido).
7.1. **Marcar o negócio no HubSpot** (logo depois de criar o projeto, antes do resto): gravar no campo
   `observacao` o texto `CRIADO NO ARTIA em dd/mm/aaaa | ` seguido do texto que já existia no campo (sem apagar
   nada; se estava vazio, só `CRIADO NO ARTIA em dd/mm/aaaa`). É a ÚNICA alteração permitida no HubSpot. Se a
   gravação falhar, seguir com o resto e reportar (a proteção de duplicados por deal id/nº de proposta continua).
8. **Lançamento financeiro**: receita realizada (`kind = accomplished`, `classification = revenue`) no projeto,
   título "Valor do contrato - <Nº proposta>", data = data de fechamento, valor = `amount`.
   Sem valor → não lança e reporta.
9. **Atividades de cargo** — horas por cargo vindas de Horas Projetadas, só os cargos com horas > 0:
   `CF` = CF1 + CF2 (uma única atividade) · `CT` = CT · `ABAP` = CTA · `GP` = GP · `GS` = GS ·
   `DEV` = Desenvolvedor Java.
   - **Grupo Suporte (sempre)**: criar uma pasta por mês entre Início e Término estimado, nome
     `NN - Mês / AA`, onde NN é a sequência do mês dentro do contrato com 2 dígitos (01 = mês de início), para a
     ordem alfanumérica seguir a ordem do contrato (ex.: contrato dez/26–mai/27 → "01 - Dezembro / 26",
     "02 - Janeiro / 27", …, "06 - Maio / 27"); em cada pasta, uma atividade por cargo com o esforço estimado do cargo (as horas
     são replicadas em todos os meses), início = 1º dia do mês, término = último dia do mês.
     Os títulos CF/CT/ABAP/GS são os mesmos que a rotina Suporte→Artia usa como atividades de saldo.
   - **Grupo Projetos**: só quando "Tanque de Horas?" = Sim, criar no projeto uma atividade por cargo com o esforço.
10. **Estrutura no SharePoint — somente grupo Projetos ("01. Projetos em Andamento")**, para cada projeto criado
    nesta execução (não vale para o grupo Suporte nem para projetos já existentes). Usar o conector Microsoft 365.
    **Nunca** excluir, mover, renomear ou sobrescrever nada no SharePoint; só criar pastas, copiar e criar o TXT.
    a. **Achar a oportunidade no Comercial**: procurar pasta cujo nome começa com o Nº de proposta normalizado
       (ex.: `PS_216_2026`, comparação sem acento/caixa; aceitar `PS_216_2026 -`, `PS_216_2026_`) dentro de
       `J2R Comercial` (descartar resultados de "J2R Comercial Legado" e de outras bibliotecas). A pasta-mãe dela é a
       **pasta comercial do cliente** (ex.: `J2R Comercial/K-LMNO/KODAK`).
       Se não achar a oportunidade, procurar a pasta do cliente em `J2R Comercial/<faixa>/` pelo nome da empresa
       (mesma normalização do passo 6); se também não achar, usar o nome da empresa do HubSpot.
    b. **Pasta do cliente em `J2R Projetos`**: procurar, entre as filhas diretas de `J2R Projetos`, pasta com o mesmo
       nome da pasta comercial do cliente (sem acento/caixa/pontuação; ex.: "LOJA ELÉTRICA" ≈ "LOJA ELETRICA").
       Se não existir, criar com **o nome da pasta comercial** do cliente.
    c. **Pasta do projeto** dentro da pasta do cliente: se já existir pasta que começa com o Nº de proposta
       normalizado, usar essa (pode ter sido criada à mão). Senão, criar com o **mesmo nome da pasta da
       oportunidade no Comercial** (ex.: `PS_216_2026 - KODAK - PARAM_NOVAS SAFXs MOD RT_OBTI`); sem oportunidade
       no Comercial, usar o título do projeto no Artia.
    d. **Subpastas** (criar só as que faltam): `00.Proposta_vN` · `01.Kick Off` · `02.Execução` ·
       `03.Termos Aceite` · `04.Cutover+Golive+Hypercare` · `05.Status`.
       `vN` = a maior versão encontrada na oportunidade (pastas `v1`, `v2`, … — comparar o número, v10 > v9),
       ex.: `00.Proposta_v3`. Sem pasta de versão, o nome é `00.Proposta`. Se já existir alguma pasta que começa
       com `00.Proposta` no projeto, não criar outra nem copiar de novo (reexecução não duplica).
    e. **Copiar para a pasta 00** (cópia; o original fica no Comercial), a partir da pasta da maior versão:
       - **Price**: arquivos `.xlsx`/`.xlsm`. Se houver mais de um, copiar os que têm "price" ou o nome do cliente no
         nome do arquivo; se nenhum tiver, copiar todos.
       - **Proposta**: somente `.pdf`. Se não houver PDF, **não** copiar `.docx`/`.doc` e reportar
         "proposta em PDF não encontrada".
    f. **TXT de aviso**: se faltou a proposta em PDF e/ou o price (ou não achou a oportunidade/versão no Comercial),
       criar na pasta 00 o arquivo `LEIA-ME - documentos não encontrados.txt`, explicando o que não foi encontrado
       e onde foi procurado (caminho no Comercial), com a data da execução e o Nº de proposta.
    g. Erros no SharePoint não desfazem o que já foi criado no Artia: reportar e seguir para o próximo negócio.
11. **Alerta no Teams** — somente quando a execução criar pelo menos um projeto (sem projeto novo, não envia nada):
    postar uma mensagem no chat em grupo do Teams "Rotina HubSpot → Artia"
    (chatId `19:3b0ad1c176584cb38febdc60e08b3017@thread.v2`; membros: Alessandra Antunes, Juarez Loures,
    Roger Munhoz, Talita Lima, Carlos Eduardo de Amorim, André Fabian) usando o conector Microsoft 365, em HTML,
    com: data/hora da execução e, para cada projeto criado, o título, cliente, grupo de trabalho ("01. Projetos em
    Andamento" ou "02. Suporte em Andamento"), tipo de projeto, valor do contrato, responsável (GP) no Artia, Número Oportunidade SF
    (o valor gravado no projeto; quando em branco, escrever em negrito
    `<b>Nº Oportunidade não informado no HubSpot</b>`) e, para o grupo Projetos, o link da
    pasta criada no SharePoint e os documentos copiados/não encontrados. Uma única mensagem por execução. Não
    mencionar pendências internas da rotina (falhas de push etc.). Se o envio falhar, registrar no relatório e seguir.
12. **Aviso individual ao GP** — para cada projeto criado nesta execução cujo responsável (GP) foi encontrado no
    passo 7 (os dois grupos), usando o conector Microsoft 365:
    a. **E-mail** (um por projeto, HTML), enviado pela conta da rotina:
       - Para: o e-mail do GP (o e-mail do usuário do Artia encontrado no passo 7).
       - Cc: jose.antunes@j2rconsultoria.com.br, roger.munhoz@j2rconsultoria.com.br e o **vendedor** do negócio:
         o proprietário do negócio no HubSpot (`hubspot_owner_id` → nome via busca de proprietários), com o e-mail
         resolvido pela busca de pessoas do Microsoft 365 (usuário da organização, domínio j2rconsultoria.com.br,
         exatamente um resultado). Sem e-mail do vendedor: enviar sem ele e reportar. Não repetir endereços (se o
         GP ou o vendedor já for JC/Roger, não duplicar).
       - Assunto: `Novo projeto no Artia: <título do projeto>`.
       - Corpo: saudação ao GP; título, cliente, grupo de trabalho, tipo, valor do contrato, horas orçadas por
         cargo, datas (Suporte), Número Oportunidade SF (em negrito "Nº Oportunidade não informado no HubSpot"
         quando vazio), vendedor, link do negócio no HubSpot e, para o grupo Projetos, link da pasta no SharePoint e
         documentos copiados/não encontrados.
       - Ao final do corpo, a seção **"Próximos passos para iniciar o projeto"** (texto validado pelo usuário em
         24/12/2026), preenchendo os campos entre < > com os dados do projeto. Para o grupo Suporte, omitir as
         referências à pasta do SharePoint (passos 2 e 5/7 ficam sem link) e usar as pastas mensais já criadas no
         lugar das fases do passo 3. Mostrar no passo 3 só os cargos com horas > 0. Ver o modelo abaixo.
    b. **Mensagem no Teams direto ao GP**: abrir (ou reaproveitar) o chat 1:1 com o GP pelo e-mail dele e postar
       uma mensagem curta (HTML) com título, cliente, valor e os links (HubSpot e SharePoint). Se o Kick Off do
       passo 13.1 foi gerado, incluir a linha: "O PPT do Kick Off (v1) foi criado e salvo na pasta 01.Kick Off do
       projeto: <link do arquivo>. Valide e complete o que está em vermelho como [A PREENCHER]." Somente chat 1:1
       com o GP; não criar outros chats.
    c. Sem GP encontrado: não enviar e-mail nem mensagem individual; no alerta do grupo (passo 11) e no resumo,
       escrever **GP não definido** para o projeto.
    d. Falha no envio: não desfaz nada; registrar no resumo e seguir.
13. **E-mail de instruções de faturamento** — para cada projeto NOVO criado nesta execução (os dois grupos), um
    e-mail HTML pelo conector Microsoft 365:
    - Para: daniela.galan@j2rconsultoria.com.br (Financeiro) e roger.munhoz@j2rconsultoria.com.br.
      Cc: o vendedor (proprietário do negócio, resolvido como no passo 12a), o GP (se encontrado no passo 7) e
      jose.antunes@j2rconsultoria.com.br (+ Juarez quando houver pendência, item f). Sem duplicar endereços.
      Enviar mesmo sem GP ou sem vendedor (reportar o que faltou). (Destinatários ajustados em 24/12/2026.)
    - Assunto: `Faturamento do projeto: <título do projeto>`.
    - Conteúdo:
      0. **Mensagem inicial para a Daniela** (primeiro parágrafo do e-mail): "Daniela, por favor inclua este contrato
         no Forecast de faturamento. Seguem abaixo as informações do projeto e as parcelas previstas."
      a0. **Vigência do contrato** (aba Financeiro do negócio): Data início do contrato
         (`data_inicio_contrato_suporte_bpo_outsourcing`) e Data fim do contrato
         (`data_final_do_contrato_suporte_bpo_outsourcing`), no formato dd/mm/aaaa. Vazia → em negrito
         **Data de início/fim do contrato não informada no HubSpot**.
      a. **Empresa emissora da NFS-e**: propriedade `empresa_emissora_nfs_e` do negócio ("J2R Consultoria" ou
         "Ekemona"). Vazia → em negrito **Empresa emissora da NFS-e não informada no HubSpot**.
      b. **Nº do Pedido de Compras (PO)**: propriedade `numero_pedido_de_compras`. Vazia → em negrito
         **Nº do PO não informado no HubSpot**.
      c. **Valor total do projeto**: lido da planilha de Price (a mesma .xlsx/.xlsm da maior versão usada no passo
         10, em `J2R Comercial`; para Suporte, localizar da mesma forma pelo Nº de proposta), aba
         **"Milestone Faturamento"**, linha "VALOR TOTAL (com IMPOSTOS INCLUSO)" (célula E24). Se diferir do
         `amount` do HubSpot, mostrar os dois e destacar a diferença.
      d. **Parcelas e regra de faturamento**: o quadro da aba "Milestone Faturamento", intervalo **B9:F24**,
         reproduzido como tabela HTML (colunas: Milestone, Nº, Descrição da parcela, Valor, %). Mostrar o cabeçalho
         da linha 9 (nº de parcelas e valor da receita), só as linhas de parcela com valor > 0 e a linha de total.
         O nº de parcelas informado no e-mail é a contagem das linhas com valor > 0 (NÃO usar o número da célula
         B9, que conta linhas vazias com 0% — ex.: PS_233 mostra "11" para 2 parcelas). Linha cuja descrição tenha
         "Mensalidade"/"mensal" é cobrança recorrente: marcar "(mensal)" ao lado do valor.
         Incluir abaixo as observações que estiverem logo depois do quadro (ex.: "Vencimento das NFs em até 10 dias
         corridos após a emissão").
      f. **Pendência para o Juarez**: se houver QUALQUER pendência de informação comercial — Data início do
         contrato, Data fim do contrato, Nº do PO ou Empresa emissora da NFS-e em branco no HubSpot; Price não
         encontrado (ou sem a aba "Milestone Faturamento"); proposta em PDF não encontrada (passo 10) —, incluir logo após a mensagem inicial um comentário em destaque (negrito, fundo amarelo):
         "@Juarez, por favor atualize a Daniela com as informações que faltam: <lista dos campos em branco>.", e
         colocar juarez.loures@j2rconsultoria.com.br em Cc se ele ainda não estiver no e-mail. Sem nenhuma
         pendência, não incluir o comentário.
      g. **Mensagem no Teams para o Juarez** (só quando houver pendência do item f; uma por projeto, depois do
         e-mail): no chat 1:1 com juarez.loures@j2rconsultoria.com.br (chatId
         19:14869658-b696-4d81-8092-3dc43e778126_7e5841dc-14d5-43c3-b9ae-7f27bc3aaa0d@unq.gbl.spaces; se falhar,
         abrir/reaproveitar o chat 1:1 pelo e-mail), mensagem HTML curta: "Juarez, o projeto <título> (cliente
         <cliente>) foi criado no Artia, mas faltam informações para o faturamento:" + lista em negrito das
         pendências + "Por favor, entre em contato com a Daniela para atualizar essas informações, ou responda o
         e-mail 'Faturamento do projeto: <título>' completando o que falta." + link do negócio no HubSpot. Sem
         pendência, não enviar. Falha no envio: registrar e seguir.
      e. Dados de identificação: cliente, Nº de proposta, Número Oportunidade SF, vendedor, GP, links do negócio no
         HubSpot e do projeto/pasta.
    - **Mensagem no Teams para a Daniela** (um por projeto criado, depois do e-mail): no chat 1:1 com
      daniela.galan@j2rconsultoria.com.br (chatId 19:14869658-b696-4d81-8092-3dc43e778126_b28ea7c7-47cc-41e3-8fa9-b22a6a8643b0@unq.gbl.spaces;
      se falhar, abrir/reaproveitar o chat 1:1 pelo e-mail), mensagem HTML curta: "Daniela, novo projeto para incluir
      no Forecast de faturamento: <título>" + cliente, empresa emissora, valor total (Price), nº de parcelas,
      datas do contrato e PO (vazios → em negrito "não informado no HubSpot"), e "Detalhes completos no e-mail
      'Faturamento do projeto: <título>'". Se houver pendência do item f, acrescentar "O Juarez foi avisado para te passar
      as informações que faltam." Falha no envio: registrar e seguir.
    - Price não encontrado, sem a aba "Milestone Faturamento" ou ilegível: enviar o e-mail com a, b e e e, no lugar de
      c/d, em negrito **Price não encontrado — valor e parcelas a confirmar com o vendedor**; reportar no resumo.
    - Falha no envio não desfaz nada: registrar e seguir.
13.1. **Kick Off v1 (somente grupo Projetos)** — para cada projeto NOVO do grupo 01 com a pasta do projeto criada
    no SharePoint (passo 10), gerar o PPT de Kick Off a partir do modelo J2R e salvá-lo na subpasta `01.Kick Off`:
    a. Ler a proposta (PDF/DOCX da maior versão copiada no passo 10), o Price e o negócio no HubSpot.
    b. Escrever `dados.json` no formato de `kickoff/exemplo_PS_233.json` (mesmas chaves e quantidades de itens:
       escopo 4 colunas × até 4 itens, cronograma com as fases, metodologia 7 fases, premissas 6, riscos 5 com nível
       CRÍTICO/ALTO/MÉDIO/BAIXO, equipe J2R 4 linhas e cliente 5 linhas, governança 5, próximos passos 4). Usar só o
       que está na proposta/Price/HubSpot; o que não estiver (datas das fases, consultores, equipe do cliente,
       prazos, logo) vai como `[A PREENCHER]` — o gerador pinta esses textos de vermelho. Cabeçalho
       `<CLIENTE> | PS_nnn_aaaa`; capa com GP e mês/ano da execução; GP = responsável do passo 7 (sem GP:
       `[A PREENCHER]`).
    c. Rodar `python3 kickoff/gerar_kickoff.py kickoff/template_kickoff.pptx dados.json "<saida>.pptx"` (se faltar
       a biblioteca: `pip install python-pptx lxml`). Conferir o texto do resultado (sem sobras do modelo da Loja
       Elétrica: grep por "Loja", "Talita", "PS_198" deve dar vazio).
    d. Enviar com a ferramenta de upload do SharePoint para `01.Kick Off`, nome `PS_nnn_aaaa_<Cliente> - Kickoff_v1.pptx`,
       usando `contentBase64` como referência de arquivo (`sha256:<hex>:<caminho absoluto>`) e conflito = falhar
       (nunca sobrescrever; se já existir, não enviar e reportar).
    e. Avisar o GP: no e-mail do passo 12a, incluir o parágrafo "O template v1 do Kick Off foi criado na pasta
       01.Kick Off (link). Valide o conteúdo e complete o que está em vermelho como [A PREENCHER] (logo, datas do
       cronograma, consultores, equipe do cliente, prazos)"; na mensagem 1:1 do Teams (12b), uma linha com o link.
       Por isso, gerar o Kick Off ANTES de enviar o e-mail/Teams ao GP.
    f. Falha em qualquer etapa: não bloqueia o resto; reportar "Kick Off não gerado: <motivo>" e não citar o Kick Off
       nos avisos ao GP.
14. **Relatório** da execução: projetos criados (cliente, grupo, título), duplicados ignorados, pendências,
    e, para o grupo Projetos, o caminho criado no SharePoint, a versão copiada e os arquivos copiados/não encontrados.
    Registrar a execução no Histórico abaixo (commit na branch da rotina).

### Modelo — "Próximos passos para iniciar o projeto" (e-mail ao GP, passo 12a)

Em HTML (títulos em negrito, listas com marcadores):

**Próximos passos para iniciar o projeto**

1. **Conferir o projeto no Artia**
   - Abra o projeto **<título>** no grupo **<grupo de trabalho>**.
   - Confira cliente, tipo de projeto, ERP, Horas Orçadas e o lançamento de receita.
   - Preencha o que ficou em branco: Produto, Tipo de Integração e, se faltar, ERP e Nº Oportunidade SF.
2. **Ler a proposta vendida**
   - Na pasta do projeto no SharePoint, abra a `00.Proposta_vN` e leia a proposta e o price: <link>.
   - Confirme escopo, premissas e horas por cargo. Se algo não bater com o Artia, fale com o vendedor <nome>.
3. **Planejar o cronograma**
   - Informe no projeto o Início e o Término estimados.
   - Crie as pastas de fase, por exemplo Kick Off, Levantamento, Configuração, Testes, Go-live e Hypercare.
   - Crie as atividades de cada fase com datas e esforço estimado.
   - A soma do esforço deve respeitar as Horas Orçadas: <total>, sendo <horas por cargo com horas > 0>.
4. **Alocar os consultores**
   - Adicione os consultores como participantes do projeto.
   - Em cada atividade, informe o responsável, as datas e as horas estimadas.
   - Confira a disponibilidade de cada consultor no período, para não sobrecarregar.
5. **Preparar e agendar o Kick Off**
   - Monte a apresentação de Kick Off e salve na pasta `01.Kick Off` do SharePoint.
   - Agende a reunião com o cliente e com o time alocado.
6. **Iniciar o projeto**
   - Depois do Kick Off, mude o status do projeto de **"Não Iniciado"** para **"Em Andamento"** e informe o Início real.
   - Avise os consultores para começarem a apontar horas nas atividades.
7. **Acompanhar**
   - Registre o status report semanal na pasta `05.Status` do SharePoint.
   - Acompanhe no Artia as horas apontadas contra as Horas Orçadas.

### Mapa de ERP (HubSpot → Artia)

| HubSpot | Artia |
|---|---|
| SAP 4 HANA | SAP S/4HANA |
| SAP ECC, SAP 6.0, SAP ECC R/3 6.0 | SAP ECC 6.0 |
| SAP B1 | SAP B1 |
| ORACLE - EBS, Oracle (ORACLE - 12) | Oracle EBS r12 |
| ORACLE - CLOUD, ORACLE - FUSION - 13, FUSION | Oracle Cloud Fusion |
| ORACLE NETSUITE, NET SUITE | Oracle Net Suite |
| PROTHEUS, TOTVS - MICROSIGA, MICROSIGA | TOTVS Protheus |
| TOTVS - DATASUL | TOTVS Datasul |
| MEGA SISTEMAS, MEGA | Mega |
| PRÓPRIO | PRÓPRIO |
| DYNAMICS AX | AX Dynamics 2012 |

## Histórico de execuções

### 24/11/2026 (manual, 1ª execução)
- HubSpot: datas do contrato do negócio "Loja Elétrica - Contrato Suporte Tax One e Módulos RT" preenchidas a pedido
  (início 01/12/2026, fim 31/05/2027).
- Negócios avaliados (entrada em "Fechado ganho" desde 16/11/2026): 6.
- **Criados**
  - Cliente "Loja Elétrica Ltda." (70633) e pastas "Loja Elétrica Ltda." em 01. Projetos (6812125) e 02. Suporte (6812126)
    — a empresa é "Cliente base", mas não havia pasta.
  - Projeto 6812127 "PS_198_2026 - Loja Elétrica - Implantação Módulo RT" (Projeto de Implantação, ERP SAP S/4HANA,
    Horas Orçadas 640 = CF 480 + CTA 64 + GP 96, Tanque = Não) + receita realizada R$ 130.519,30 (6604500).
  - Projeto 6812128 "PS_209_2026 - Loja Elétrica - Contrato Suporte Tax One e Módulos RT" (Suporte Tax One, ERP SAP S/4HANA,
    01/12/2026 → 31/05/2027, Tanque = Não) + receita realizada R$ 51.000,00 (6604501).
    Pastas mensais 6812129, 6812131, 6812132, 6812133, 6812134, 6812135 (dez/26 → mai/27) com atividades CF e GS
    (dia 1 → último dia do mês); criadas com CF 300h e GS 48h, corrigidas no mesmo dia (ver abaixo).
- **Duplicados ignorados**: QUALICORP PS_148_2026 (projeto 6759376) e PS_090_2026 (projetos 6759373/6759374/6759375).
- **Pendente**: PS_182_2026 — "Consultoria DERE - (BPO)" (65162328482) e "QUALICORP - Consultoria/BPO - DeRE 1º evento"
  (68559093927) são o mesmo contrato (gerarão 1 projeto no grupo Suporte), mas estão sem Data início/final do contrato.

### 24/11/2026 (ajustes manuais)
- Regra nova: pastas mensais do grupo Suporte numeradas pela sequência do contrato (`NN - Mês / AA`).
  Pastas do PS_209_2026 renomeadas: 01 - Dezembro / 26 · 02 - Janeiro / 27 · 03 - Fevereiro / 27 ·
  04 - Março / 27 · 05 - Abril / 27 · 06 - Maio / 27.
- Horas mensais do PS_209_2026 corrigidas no HubSpot (CF1 50h, GS 8h) e replicadas no Artia: as 6 atividades CF
  (34091492/94/96/98, 34091500/02) passaram de 300h para 50h e as 6 GS (34091493/95/97/99, 34091501/03) de 48h para 8h.

### 17/12/2026 (ajuste manual)
- Regra nova: todo projeto criado pela rotina recebe "Número Oportunidade SF" = "Nº Oportunidade Thomson" do negócio,
  só quando preenchido no HubSpot (em branco → fica em branco). Vale apenas para projetos criados daqui em diante.

### 18/12/2026 (ajuste manual)
- Regra nova (passo 10): para projetos novos do grupo "01. Projetos em Andamento", criar no SharePoint
  `J2R Projetos/<CLIENTE>/<pasta da oportunidade>/` com 00.Proposta_vN … 05.Status e copiar o price (.xlsx/.xlsm) e a
  proposta (.pdf) da maior versão da oportunidade em `J2R Comercial`; sem PDF, não copia o .docx; o que faltar
  vira um TXT de aviso na pasta 00 e entra no relatório. Não aplicado retroativamente (estruturas existentes foram
  criadas à mão).
- Confirmado com o usuário: o Nº Oportunidade Thomson vai no campo "Número Oportunidade SF" (não na Justificativa).
  Projeto PS_216_2026 (KODAK, 6837763): Justificativa limpa e "Número Oportunidade SF" corrigido de 15593058 para
  15593057 (valor do HubSpot).

### 18/12/2026 (agendada, 12h51 BRT — registrada a partir da sessão manual, pois o push da rotina foi recusado)
- 22 negócios avaliados; 10 de Subscrição/Desenvolvimento ignorados. Nenhum projeto criado; nada criado no SharePoint.
- Duplicados (já existiam): PS_216_2026 KODAK · PS_209_2026 e PS_198_2026 Loja Elétrica · PS_202_2026 Envu ·
  PS_192_2026 e PS_165_2026 Hydratight · PS_148_2026 e PS_090_2026 QUALICORP · AVIVA. Nada faltando para completar.
- Pendências: sem datas de contrato no HubSpot — PS_225_2026 (SKY BRASIL, aditivo Suporte DFe SaaS 8h),
  PS_210_2026 (LOGICALIS, aditivo Suporte Tax One), PS_182_2026 (QUALICORP, 2 negócios). AVIVA: Artia PS_108_2026 x
  HubSpot PS_180_2026.
- Push do histórico recusado: repositório jotace1977/CLAUDE_ARTIA não está nas fontes da rotina.

### 18/12/2026 (ajuste manual — alerta)
- Regra nova (passo 11): quando a execução criar projeto, postar o resumo no chat em grupo do Teams
  "Rotina HubSpot → Artia" (criado hoje com Alessandra, Juarez, Roger, Talita, Carlos Amorim e André).

### 18/12/2026 (execução manual pelo usuário + correção)
- Criado PS_200_2026 - Falconi - Implantação Modulo RT (Artia 6845012, negócio 67086283610).
- Regra corrigida: o cargo "Desenvolvedor Java" (`desenvolvedor_java`) passa a entrar em Horas Orçadas e gera a
  atividade `DEV`. Horas Orçadas do PS_200_2026 corrigidas de 760 para 840 (CF1 576 + GP 184 + DEV 80).

### 18/12/2026 (disparo manual às 15h26 BRT — registrada a partir da sessão manual, pois o push da rotina foi recusado)
- Disparo anterior (15h22) não viu o PS_193_2026: o negócio entrou em "Fechado ganho" às 15h21m43s e a busca do
  HubSpot ainda não o retornava.
- **Criado**: projeto 6845193 "PS_193_2026 - DECOLAR - Atualização do Tax One - Oracle R12" (grupo 01, pasta DECOLAR
  existente; negócio 66895708712). TK, ERP Oracle EBS r12, Horas Orçadas 1118 (CF 616 + CT 296 + GP 206),
  Tanque Não, Número Oportunidade SF em branco (vazio no HubSpot). Receita realizada R$ 200.723,57 em 18/12/2026.
- SharePoint: pasta do PS_193 em `J2R Projetos/DECOLAR` já existia (criada à mão, com 00.Proposta_v2 e "05.Satatus");
  nada criado nem copiado. No Comercial a maior versão é a v3 — conferir com o time.
- Teams: alerta enviado no chat "Rotina HubSpot → Artia".
- Duplicados e pendências: os mesmos da execução das 12h51.

### 18/12/2026 (disparo manual às 15h36 BRT — registrada a partir da sessão manual, pois o push da rotina foi recusado)
- 25 negócios avaliados. **Criado**: projeto 6845242 "PS_195_2026 - DECOLAR - Implantação Módulo da RT" (grupo 01,
  pasta DECOLAR existente). TK, ERP Oracle EBS r12, Horas Orçadas 376 (CF 200 + CT 120 + GP 56), Tanque Não,
  Número Oportunidade SF 15593509. Receita realizada R$ 67.284,68 em 18/12/2026.
- SharePoint: pasta do PS_195 em `J2R Projetos/DECOLAR` já existia (criada à mão, 00.Proposta_v2 e "05.Satatus");
  nada criado nem copiado. No Comercial a maior versão é a v3.
- Teams: alerta enviado. Duplicados e pendências: os mesmos das execuções anteriores (PS_193 agora entre os duplicados).

### 24/12/2026 (ajuste manual — responsável)
- Regra nova (passo 7): o responsável do projeto no Artia vem do campo "Gerente do Projeto" (`gerente_do_projeto`)
  do negócio, procurado entre os usuários do Artia; sem correspondência, fica a conta da rotina e é reportado.
  O GP também passa a aparecer no alerta do Teams. Não aplicado a projetos já existentes.

### 24/12/2026 (ajuste manual — aviso ao GP)
- Regra nova (passo 12): ao criar projeto com GP encontrado, e-mail ao GP com cópia para JC, Roger e o vendedor
  (proprietário do negócio no HubSpot), e mensagem 1:1 no Teams para o GP. Sem GP: sem aviso individual.
- E-mail ao GP passa a trazer a seção "Próximos passos para iniciar o projeto" (modelo validado pelo usuário).
- Regra nova (passo 13): e-mail de instruções de faturamento por projeto criado (vendedor + GP, cc Roger, JC e
  Daniela Galan) com empresa emissora da NFS-e, PO, valor total e quadro de parcelas do Price (B9:F24).
- E-mail de faturamento: mensagem inicial para a Daniela incluir no Forecast de faturamento, datas de início/fim do
  contrato e comentário para o @Juarez quando datas ou PO estiverem em branco.
- Mensagem no Teams para a Daniela a cada projeto criado, resumindo o e-mail de faturamento.
- Pendência do Juarez ampliada (datas, PO, empresa emissora, Price ou proposta PDF não encontrados) e mensagem no
  Teams 1:1 para o Juarez quando houver pendência.
- Regra nova (passos 3 e 7.1): negócio com "CRIADO NO ARTIA" no campo Observação é ignorado; ao criar o projeto, a
  rotina grava "CRIADO NO ARTIA em dd/mm/aaaa | " no início do campo, mantendo as anotações existentes.
- Marcação retroativa (24/12/2026, manual): "CRIADO NO ARTIA | " gravado no início do campo Observação, mantendo o
  texto anterior, nos negócios PS_198 Loja Elétrica Implantação (67085164659), PS_209 (67823324449), PS_216 KODAK
  Implantação (68662893715), PS_202 Envu (67505109365), PS_192 (66895706408) e PS_165 (64877372427) Hydratight,
  PS_200 Falconi Implantação (67086283610), PS_193 (66895708712) e PS_195 (66895771453) DECOLAR. Não marcados:
  QUALICORP PS_148/PS_090/PS_182 e AVIVA (seguem protegidos pela checagem de duplicados).
- Marcação retroativa complementar (24/12/2026, manual): "CRIADO NO ARTIA" também em QUALICORP PS_148 (64435002728)
  e PS_090 (61764898911) e AVIVA PS_180 (65076764962). PS_182 QUALICORP NÃO marcado: ainda não tem projeto (pendência
  de datas de contrato).

### 24/12/2026 (agendada, 12h51 BRT)
- 27 negócios avaliados. 12 já marcados "CRIADO NO ARTIA" ignorados (PS_198, PS_209, PS_216, PS_202, PS_192, PS_165,
  PS_200, PS_193, PS_195, PS_148, PS_090, AVIVA). 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- **Criado**: projeto 6860467 "PS_233_2026 - IMPLANTACAO CONVERTER ND e NC" (grupo 01, pasta CAF 6759260, cliente CAF
  68147; negócio 70096034155). TK, ERP SAP S/4HANA, Horas Orçadas 16 (CF 12 + GP 4), Tanque Não (sem atividades de
  cargo), responsável Carlos Amorim, Número Oportunidade SF em branco (vazio no HubSpot). Receita realizada
  R$ 3.168,00 em 24/12/2026.
- HubSpot: negócio 70096034155 marcado "CRIADO NO ARTIA em 24/12/2026" (o campo estava vazio).
- SharePoint: criada `J2R Projetos/CAF/PS_233_2026 - CAF - DFe Converter ND e NC` com 00.Proposta_v1 a 05.Status;
  copiados Price_v1.xlsm e Proposta_v1.pdf.
- Enviados: alerta no grupo do Teams; e-mail e mensagem 1:1 ao GP; e-mail de faturamento; Teams para a Daniela e para
  o Juarez.
- Pendências do PS_233 (Juarez): Data início e Data fim do contrato e Nº do PO em branco no HubSpot.
  Conferir: Price R$ 3.778,50 x HubSpot R$ 3.168,00 (diferença = mensalidade R$ 610,50); horas do Price
  (CF1 16h + Mensalidade 3h) x HubSpot (CF 12h + GP 4h).
- Pendências (não criados, sem datas de contrato no HubSpot): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS),
  PS_182_2026 (QUALICORP, 2 negócios).
- Push do histórico recusado na sessão agendada (repo fora das fontes da rotina); registrado manualmente na sessão
  principal.
- Kick Off v1 do PS_233_2026 gerado pelo modelo (kickoff/) e salvo manualmente em `J2R Projetos/CAF/PS_233_2026 - CAF -
  DFe Converter ND e NC/01.Kick Off/PS_233_2026_CAF - Kickoff_v1.pptx`; Carlos Amorim avisado por e-mail (cc JC e
  Roger) e Teams 1:1. Regras novas: passo 13.1 (Kick Off automático no grupo 01) e destinatários do e-mail de
  faturamento (Para Daniela e Roger; Cc vendedor, GP, JC, + Juarez se pendência).

### 24/12/2026 (execução manual de teste, 13h04 BRT)
- Objetivo: confirmar que o repositório está nas fontes da rotina e que o push do histórico funciona.
- 27 negócios avaliados (os mesmos da execução das 12h51). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  nos dois grupos do Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo, nada a fazer em SharePoint, Kick Off, Teams (grupo, GP, Daniela, Juarez), e-mails (GP e faturamento)
  e marcação no HubSpot.

### 25/12/2026 (agendada, 07h51 BRT)
- 27 negócios avaliados (os mesmos de 24/12/2026). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  nos dois grupos do Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.
- A conferir com o time: no grupo Suporte há dois projetos ENVU parecidos, PS_202_2026 (6817310, criado pela rotina) e
  PS_204_2026 "BPO TAX ONE" (6807844, criado à mão em 17/11), ambos com término em 31/10/2027 — possível duplicidade.

### 25/12/2026 (agendada, 12h51 BRT)
- 27 negócios avaliados (os mesmos da execução das 07h51). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot): PS_225_2026 (SKY BRASIL), PS_210_2026
  (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 26/12/2026 (agendada, 07h51 BRT)
- 27 negócios avaliados (os mesmos de 25/12/2026). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  nos dois grupos do Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 26/12/2026 (agendada, 12h51 BRT)
- 27 negócios avaliados (os mesmos da execução das 07h51). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  nos dois grupos do Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 27/12/2026 (agendada, 07h51 BRT)
- 27 negócios avaliados (os mesmos de 26/12/2026). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 27/12/2026 (agendada, 12h51 BRT)
- 27 negócios avaliados (os mesmos da execução das 07h51). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 28/12/2026 (agendada, 07h51 BRT)
- 27 negócios avaliados (os mesmos de 27/12/2026). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 28/12/2026 (agendada, 12h51 BRT)
- 27 negócios avaliados (os mesmos da execução das 07h51). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 29/12/2026 (agendada, 07h51 BRT)
- 27 negócios avaliados (os mesmos de 28/12/2026). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 29/12/2026 (agendada, 12h51 BRT)
- 27 negócios avaliados (os mesmos da execução das 07h51). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 30/12/2026 (agendada, 07h51 BRT)
- 27 negócios avaliados (os mesmos de 29/12/2026). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 30/12/2026 (agendada, 12h51 BRT)
- 27 negócios avaliados (os mesmos da execução das 07h51). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  nos dois grupos do Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 31/12/2026 (agendada, 07h51 BRT)
- 27 negócios avaliados (os mesmos de 30/12/2026). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 31/12/2026 (agendada, 12h51 BRT)
- 27 negócios avaliados (os mesmos da execução das 07h51). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  nos dois grupos do Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 01/01/2027 (agendada, 07h51 BRT)
- 27 negócios avaliados (os mesmos de 31/12/2026). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 01/01/2027 (agendada, 12h51 BRT)
- 27 negócios avaliados (os mesmos da execução das 07h51). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 02/01/2027 (agendada, 07h51 BRT)
- 27 negócios avaliados (os mesmos de 01/01/2027). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.

### 02/01/2027 (agendada, 12h51 BRT)
- 27 negócios avaliados (os mesmos da execução das 07h51). **Nenhum projeto criado.**
- 13 já marcados "CRIADO NO ARTIA" ignorados: PS_233, PS_216, PS_209, PS_202, PS_200, PS_198, PS_195, PS_193, PS_192,
  PS_180 (AVIVA), PS_165, PS_148 e PS_090. 10 de Subscrição/Desenvolvimento ignorados pela Oferta.
- Pendências (não criados, sem Data início/final do contrato no HubSpot; conferido que não há projeto com esses números
  no Artia): PS_225_2026 (SKY BRASIL), PS_210_2026 (LOGICALIS), PS_182_2026 (QUALICORP, 2 negócios).
- Sem projeto novo: nada criado no SharePoint, nenhum Kick Off, nenhum alerta/mensagem no Teams, nenhum e-mail e
  nenhuma marcação no HubSpot.
