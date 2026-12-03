# Demonstrativos de Pagamento J2R — Histórico e Pendências

Última atualização: 03/12/2026

## Objetivo

Executável em Python (clique duplo, igual ao emissor de notas fiscais), rodando no computador do José Carlos ou da Daniela (ambos com Excel instalado), que:

1. Pergunta o mês de referência (ex.: 11/2026).
2. Conecta **direto na API do Artia** (não usa o conector do Claude) com Client ID + Secret guardados num arquivo de configuração numa pasta — mesmo papel do certificado digital no emissor de notas.
3. Puxa todos os apontamentos do mês e separa **aprovados** (vão para o demonstrativo) e **não aprovados** (vão para relatório à parte).
4. Lê a **planilha de cadastro de profissionais** e a **planilha Forecast** (comissões) no Google Drive.
5. Gera um demonstrativo por profissional no modelo J2R (Excel + PDF, PDF salvo pelo próprio Excel) e o relatório de horas não aprovadas.
6. Mostra um resumo final com avisos.

## O que já foi feito

- **Piloto novembro/2026** (pasta `demonstrativos/2026-11`): demonstrativos de Welder, Fabiana, Talita e Deocleciano (Excel + PDF) com o total de horas aprovadas e lista detalhada dos apontamentos aprovados; relatório `Horas_Nao_Aprovadas_-_Novembro_2026.xlsx` (abas Resumo e Detalhe).
- Organização Artia usada: J2R Consultoria (ref. 165411).
- Regra de aprovação confirmada: aprovado = status 3 (com aprovador e data); 1 = aguardando aprovação; 4 = reprovado (com comentário do aprovador); vazio = sem aprovação registrada.
- André ficou fora do piloto: 0 horas aprovadas em novembro (167 aguardando aprovação = 138,6 h; 2 sem aprovação = 3 h).
- Igor de Paula Quirino (equipe Artia) excluído dos demonstrativos; aparece no relatório de não aprovadas (2 reprovados, 3 h, projeto de treinamento).
- **Modelo da planilha de cadastro** criado (`demonstrativos/cadastro/Cadastro_Profissionais_Demonstrativos.xlsx` — NÃO vai para o GitHub por conter dados bancários; a versão final fica só no Google Drive). Colunas: Nome, E-mail no Artia, Ativo, Tipo de remuneração (HORA/FIXO), Aponta horas (SIM/NÃO), Cargo, Área, Valor fixo, Valor hora, Favorecido, CNPJ/CPF, Banco, Agência, Conta, Observações.
- Pesquisa da API do Artia: GraphQL; chave gerada em *Configurar Organização → Integrações → Gerar chaves para API* (Client ID + Secret; o Secret só aparece uma vez); token via `authenticationByClient`, válido 1 h; limite 100 requisições/min. **Não confirmado**: nome exato da consulta de apontamentos e dos campos de aprovação — o programa terá um "modo teste de conexão" que descobre isso.
- Scripts do piloto em `demonstrativos/piloto_scripts/` (referência para o programa final).

## Regras definidas

| Remuneração | Aponta horas | Demonstrativo |
|---|---|---|
| HORA | SIM | Valor = horas aprovadas × valor hora + lista de horas aprovadas |
| FIXO | SIM | Valor = fixo mensal; horas aprovadas só informativas + lista |
| FIXO | NÃO | Valor = fixo mensal, sem parte de horas (ex.: Juarez, Érica, Alessandra, Graziele) |
| HORA | NÃO | Inválido — programa avisa e não gera |

- Ligação planilha ↔ Artia pelo **e-mail**, não pelo nome.
- Avisos: pessoa com horas aprovadas fora do cadastro; pessoa que "aponta horas" sem horas aprovadas; campos obrigatórios em branco.
- **Comissões (variáveis)**: cada nota fiscal que gera comissão vira uma linha no quadro "Demonstrativo das Comissões" (Cliente, Referência, Horas, Taxa hora, S/ imposto, Bruto faturado, Líquido, %, Comissão); total vai para "Total das Comissões". Fonte: planilha **Forecast** (colunas de comissão do Juarez — se tem, valor e %; coluna da Alessandra com %; colunas dos meses com o valor da NF emitida) + **aba de log/status das notas** do emissor (para obter o número da NF).

## Pendências — perguntas para o José Carlos

1. **Planilha Forecast**: enviar (pode ser cópia). Confirmar quais colunas são da comissão do Juarez e da Alessandra, e o nome/estrutura da aba de log das notas.
2. **Base da comissão**: o % incide sobre o bruto faturado, o líquido ou o valor sem imposto? Se não for bruto, qual % de imposto descontar (ou vem do Forecast)?
3. **Juarez com valor e % preenchidos**: qual prevalece?
4. **Total a receber**: comissões somam ao fixo/horas no "Valor Total Bruto da NF"?
5. **Para quem recebe por HORA**: confirmar que "Valor Total Bruto da NF" = horas × valor hora (hoje o modelo puxa só o valor fixo).
6. **Impostos e descontos** (IRRF 1,5%, PCC 4,65%, ISS 5%, total descontos): hoje vêm zerados no modelo. Devem ser calculados por profissional? Precisa de coluna no cadastro indicando quem tem retenção?
7. **André**: confirmar classificação FIXO + aponta horas SIM (R$ 19.000).
8. **Nota fiscal "de quem"**: na seção "Dados para emissão da NF" o modelo traz J2R Soluções Tecnológicas. Algum profissional emite contra a Equemona? Precisa de coluna "empresa pagadora" no cadastro?
9. **Chave da API do Artia**: gerar (Client ID + Secret) e guardar — não mandar o Secret pela conversa.
10. **Caminho da pasta no Google Drive** (Drive sincronizado no computador) onde ficam cadastro, Forecast, modelo e saída.
11. **Código do emissor de notas**: enviar para reaproveitar a forma de empacotar o executável e de ler as pastas/config.
12. **Planilha de cadastro preenchida** com todos os profissionais (incluindo nomes completos de Juarez, Érica, Alessandra, Graziele e demais).

## Próximos passos (após as respostas)

1. Montar o executável com modo "teste de conexão" Artia → José Carlos roda e envia o relatório técnico.
2. Ajustar consultas da API e regras de comissão.
3. Rodar novembro/2026 e comparar com o piloto.
4. Entregar para a Daniela com instruções de uso.
