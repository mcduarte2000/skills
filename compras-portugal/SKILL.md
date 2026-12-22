---
name: compras-portugal
description: Carregar quando o utilizador pedir para encontrar o melhor preço, comparar preços ou decidir onde comprar um produto em Portugal. Cobre as Amazon europeias com envio para Portugal (incluindo a amazon.es, com Prime), lojas portuguesas (Fnac.pt, El Corte Inglés, Worten, Rádio Popular, Darty, PCDIGA, Globaldata), lojas locais em Lisboa, o dealdar.pt e, quando indicada a marca, o site oficial da marca. Devolve a descrição do produto com a página oficial e análises, e uma tabela comparativa de preços com links diretos e uma recomendação.
---

# Compras em Portugal: encontrar os melhores preços

Encontrar o melhor preço total (com portes) para um produto vendido e entregue em Portugal, apresentando os resultados numa tabela comparativa e uma recomendação fundamentada.

## Lojas a verificar

Pesquisar **sempre** nas lojas seguintes, salvo pedido em contrário:

### Amazon europeias com envio para Portugal

- **amazon.es** — o utilizador tem **Prime**: portes grátis e entrega rápida; verificar sempre em primeiro lugar.
- **amazon.fr**, **amazon.de**, **amazon.it**, **amazon.nl**, **amazon.be**, **amazon.pl**, **amazon.se** — verificar quando o produto existir; comparar preço e portes para Portugal. **O Prime do utilizador só dá portes grátis na amazon.es**; nas restantes, apurar sempre o custo real dos portes para Portugal, sem presumir portes grátis.
- Confirmar sempre se o artigo (e o vendedor *marketplace*) envia para Portugal; nem todos os artigos ou vendedores enviam.
- **As páginas da Amazon bloqueiam a leitura automática (403, confirmado em 22/12/2026)** — não tentar abri-las diretamente; apurar os preços via `web_search` e rastreadores/agregadores que as citem ao vivo, e confirmar sempre o valor no checkout com morada portuguesa (a Amazon substitui o IVA local pelo PT de 23%).

### Lojas portuguesas

- **Fnac.pt**
- **El Corte Inglés** (`elcorteingles.pt`)
- **Worten** (`worten.pt`)
- Em pesquisas de tecnologia e eletrónica, verificar sempre: **Rádio Popular** (`radiopopular.pt`) e **Darty** (`darty.pt`).
- Em informática e componentes, verificar: **Globaldata** (`globaldata.pt`), **PCDIGA** (`pcdiga.com`; o `pcdiga.pt` redireciona para lá), **PCComponentes** (`pccomponentes.pt`) e **Chip7** (`chip7.pt`).
- Outras lojas portuguesas relevantes para a categoria, quando aplicável (ex.: Decathlon para desporto; **Mauser**, `mauser.pt` — catálogo limitado: em três pesquisas de 22/12/2026 (Garmin, Amazfit, iPhone) nunca teve os produtos; verificar só quando for plausível ter o artigo).
- Usar sempre a versão portuguesa do site de cada loja (ex.: `decathlon.pt`, nunca `decathlon.es`); sites de outros países servem apenas como referência de mercado.

### Lojas locais em Lisboa

- Procurar lojas físicas da categoria em Lisboa; indicar quando o preço só valer em loja presencial e não online.

### Agregadores e comparadores

- **dealdar.pt** — verificar sempre: compara o preço de um produto em várias lojas de uma vez e apanha promoções; serve também para descobrir lojas não previstas (abre ao vivo).
- **KuantoKusta** (`kuantokusta.pt`) — **retirado da verificação: bloqueia leitores automáticos (403, confirmado em 22/12/2026; o blog também)**. Não tentar leitura ao vivo; se um snippet indexado aparecer («desde X €»), tratá-lo sempre como «Não verificado», sem gastar tempo a abri-lo.
- Outras ferramentas de pesquisa e comparadores como auxiliares — exceto **Google Shopping** (`tbm=shop`), que bloqueia leitores automáticos (confirmado em 22/12/2026); não tentar.

### Site da marca

- Se o utilizador indicar uma marca específica, verificar sempre o **site oficial da marca**: o **preço de tabela em vigor hoje** e as **promoções em vigor** (campanhas sazonais — Natal, Black Friday —, descontos de lançamento, cashback).
- **Nunca apresentar um preço de lançamento citado em artigos de imprensa como preço atual**; se só existir esse valor, datá-lo explicitamente.
- Se a página oficial não for legível ao vivo (JavaScript, bloqueio a leitores automáticos, erro 5xx), **escalar antes de marcar «Não verificado»**, por esta ordem:
  1. páginas do site oficial indexadas pelos motores de pesquisa (ex.: `site:marca.com` e páginas de campanha/promoções);
  2. versões do site oficial para outros países da mesma região com preços em euros (ex.: Garmin Irlanda/EMEA para Portugal);
  3. cobertura recente e credível de campanhas (*deals*, sites de tecnologia).
- Indicar sempre a origem e assinalar que não houve leitura ao vivo; só depois marcar **Não verificado**, dizendo o que foi tentado.

## Como pesquisar

1. Confirmar sempre **preço, portes para Portugal continental, stock e prazo de entrega** — não inventar valores; um preço não confirmado fica marcado como **Não verificado**.
2. Preços noutra moeda: converter para euros e indicar o câmbio usado; somar custos de alfândega e IVA de importação quando aplicável (ex.: Reino Unido).
3. Registar a **data de consulta**: os preços mudam rapidamente.
4. Distinguir «vendido pela Amazon» de vendedor *marketplace* terceiro; notar a garantia e as devoluções em Portugal quando relevante.
5. Comparar sempre o mesmo modelo, edição e configuração; se as opções diferirem, assinalar na tabela.
6. **Registar sempre o URL da página do produto em cada loja verificada** — é preciso para a hiperligação no nome da loja, na tabela.
7. Quando um sítio não for legível ao vivo, tentar fontes alternativas (páginas indexadas, versões noutros países, cobertura de imprensa/deals) antes de marcar «Não verificado»; registar o que foi tentado.

## Scripts de apoio

Dois scripts acompanham este skill (na pasta `scripts/`; executar com `python3`, sem dependências externas):

- **`scripts/extrair_preco.py URL...`** — extrai nome, preço, moeda e disponibilidade de páginas de produto a partir de dados estruturados (JSON-LD e *meta tags*). Sítios que respondam 403 devolvem `"blocked": true`: aplicar a regra de escalação acima antes de marcar **Não verificado**. Não contorna proteções anti-bot.
- **`scripts/tabela_precos.py dados.json`** — monta a tabela comparativa final: converte moedas com as taxas de referência diárias do BCE (taxa e data ficam registadas na tabela), calcula totais, ordena por total crescente e assinala linhas **Não verificado**. Construir o JSON com os valores recolhidos (nunca inventados) e usar a saída como tabela da resposta, sem recalcular nem reordenar à mão.

## Apresentação: antes da tabela (produto e contexto)

Sempre que possível, abrir a resposta com:

1. **Descrição do produto** — 2 a 4 linhas: o que é, categoria e principais especificações/diferenciais relevantes para a comparação.
2. **Página oficial do produto** — ligação para a página oficial em português (ex.: `marca.com/pt-PT/…`); se não existir, usar a versão oficial mais próxima e indicar a língua.
3. **Análises e comparativos** — 2 a 4 ligações para análises e comparativos com produtos semelhantes, escolhidas das fontes reconhecidas na secção «Análises e comparativos: fontes reconhecidas»; preferir fontes em português e a página de comparação da própria marca.

## Apresentação: tabela comparativa

Apresentar os resultados numa tabela com, no mínimo, estas colunas:

| Loja | Preço | Portes | Total | Envio para PT | Prazo | Notas |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |

- **Loja**: o nome da loja é a ligação direta para a página do produto nessa loja (ex.: `[Worten](URL)`), sempre que exista URL confirmado; sem URL confirmado, deixar o nome em texto simples.
- **Total** = preço + portes (+ taxas de importação, se aplicável).
- Ordenar por total crescente.
- **Notas**: Prime, vendedor *marketplace*, garantia em Portugal, stock, diferenças de edição/configuração.
- Incluir no fim a data de consulta e a identificação exata do produto comparado (marca, modelo, edição).
- Com vários valores recolhidos, gerar a tabela com `scripts/tabela_precos.py` e usar a saída tal como está (totais, câmbios e ordenação determinísticos).

## Análises e comparativos: fontes reconhecidas

Preferir fontes com testes independentes e métodos divulgados; evitar sítios de afiliados sem testes próprios. Confirmar sempre que a análise corresponde ao modelo exato pesquisado.

### Portugal

- **DECO PROteste** (deco.proteste.pt) — associação portuguesa de consumidores; testes de laboratório independentes (compra os produtos que testa) e selos «Escolha Acertada»/«Melhor do Teste»; conteúdo maioritariamente por assinatura.
- **ZWAME** (portal.zwame.pt) e **Pplware** (pplware.sapo.pt) — as maiores referências de análise de tecnologia em português, com secções dedicadas a análises. Nota: a pesquisa interna da ZWAME bloqueia leitores automáticos — localizar os artigos via `web_search`.
- **4gnews** (4gnews.pt) — tecnologia em português; análises e primeiras impressões.

### Organizações de consumidores europeias (testes comparativos rigorosos)

- **Stiftung Warentest** (test.de, Alemanha) · **Which?** (which.co.uk, Reino Unido) · **OCU** (ocu.org, Espanha) · **Altroconsumo** (altroconsumo.it, Itália).
- As fichas de produto do idealo/dealdar agregam resumos destes testes independentes — usar esses resumos quando disponíveis.

### Referências internacionais por categoria

- **Relógios de desporto/GPS e *wearables***: DC Rainmaker (dcrainmaker.com) — a referência da categoria; Wareable (wareable.com).
- **TV, áudio e monitores**: RTINGS (rtings.com) — medições laboratoriais.
- **Portáteis e telemóveis**: Notebookcheck (notebookcheck.net); Tom's Guide (tomsguide.com).
- **Guia de compras multi-categoria**: Wirecutter (wirecutter.com, do New York Times).
- **Calçado de desporto**: RunRepeat (runrepeat.com) — testes laboratoriais e agregação de análises.
- Outras categorias: identificar o especialista reconhecido da categoria e confirmar que faz testes próprios antes de o citar; quando não houver fonte reconhecida, dizê-lo em vez de citar sítios obscuros.

## Recomendação

- Recomendar a melhor opção global, não apenas o preço mais baixo: ponderar total, prazo, garantia e fiabilidade da loja.
- Se a opção mais barata for um vendedor *marketplace* duvidoso ou sem garantia em Portugal, avisar e sugerir a alternativa seguinte.
- Justificar a recomendação em uma a três frases.

## Preferências do utilizador

- **Prime na amazon.es** (portes grátis e entrega rápida **apenas na amazon.es**; nas outras Amazons UE, apurar sempre o custo real dos portes para Portugal no checkout).
- Preferência por lojas com fatura e garantia válida em Portugal.
- Moeda de referência: euro (€).
