# Bloqueios: termos proibidos ou a traduzir

Aplicar esta lista na escrita, revisão, tradução e publicação externa. Salvo citação literal, nome oficial, código, identificador técnico ou contexto bilingue justificado, os termos da coluna «Evitar» devem ser sinalizados e substituídos conforme a nota.

## Lista de bloqueio e substituição

| Evitar | Substituir por | Condição ou nota |
| :--- | :--- | :--- |
| `Assembly da República` | `Assembleia da República` | Nome institucional em pt-PT. |
| `website`, `site` | `sítio web` ou `página` | Fora de contexto técnico; usar `página` para uma página específica. |
| `email` | `correio eletrónico` | Em texto formal/neutro, também se pode usar `endereço de correio eletrónico` quando se pede esse endereço. |
| `e-mail` | `correio eletrónico` | Preferência em texto formal/neutro; `e-mail` é admitido em contexto informal e não é erro automático. |
| `download` | `transferir` ou `descarregar` (verbo); `transferência` (nome) | Manter apenas como identificador técnico ou termo de domínio justificado. |
| `upload` | `carregar` ou `enviar` (verbo); `carregamento` (nome) | |
| `backup` | `cópia de segurança` | |
| `deadline` | `prazo` ou `data-limite` | |
| `meeting` | `reunião` | |
| `salvar` | `guardar` | Para ficheiros/dados; `salvar` mantém o sentido de rescatar. |
| `deletar` | `apagar` ou `eliminar` | |
| `configurações` | `definições` | Preferência da casa em menus e preferências de interfaces. |
| `ônibus` | `autocarro` | |
| `celular` | `telemóvel` | |
| `banheiro` | `casa de banho` | |
| `drogado` | `toxicodependente` | Linguagem não estigmatizante. |
| `vítima` (no sentido de morto) | `morto`; «o acidente foi fatal» | *Vítima* não é sinónimo de morto. |
| `posicionamento` | `posição` | Preferência editorial em texto neutro. |

## Variantes que não devem ser bloqueadas automaticamente

As preferências e listas de outras fontes não relaxam os bloqueios acima, mas também não criam erros novos. Salvo indicação em contrário do utilizador, não classificar como gralhas automáticas:

- `louça` (variante de `loiça`), `caraterística` (variante documentada; preferência da casa: `característica`) e `setorial`/`setor` (variantes; preferência editorial atual: `sectorial`/`sector`);
- `digitar`, `consertar`, `colocar`, `ok` e `por favor`, cujo uso correto depende do contexto e do registo;
- duplas grafias admitidas em `references/ao90.md` e decisões documentadas em `references/decisoes-editoriais.md`.
- preferências jornalísticas e da camada editorial opcional (`references/imprensa-e-ensaio.md`): tratar como **Aviso editorial**, nunca como bloqueio automático, até validação manual (ver `references/decisoes-editoriais.md`).

Escolher uma forma preferida e manter consistência, sem proibir mecanicamente a variante.

## Misturas de línguas e alfabetos

- Detetar e sinalizar misturas de pt-PT com pt-BR e termos, frases ou blocos noutras línguas quando não forem exigidos pelo contexto.
- Detetar alfabetos ou sistemas de escrita inesperados — por exemplo, cirílico, grego, árabe ou ideogramas — fora de citação literal, nome oficial, código ou identificador técnico.
- Não sinalizar como mistura injustificada entradas de dicionários bilingues, exemplos de tradução, transcrição IPA, símbolos matemáticos, unidades, código, identificadores técnicos ou exemplos de voz/SSML.
- Não corrigir automaticamente citações literais, nomes oficiais, código ou identificadores; em caso de dúvida, sinalizar a ocorrência em vez de inventar uma norma.

## Severidade e falsos positivos

- **Erro:** viola uma regra documentada, um bloqueio aplicável ou uma instrução explícita do utilizador.
- **Aviso:** desvio de preferência editorial, registo ou consistência que deve ser revisto.
- **Informação:** ocorrência que pode ser legítima e precisa de contexto.

As verificações determinísticas são apenas de leitura e servem para triagem, não para decidir sozinhas a norma. Registar falsos positivos e não reescrever silenciosamente texto, código, citações ou identificadores.
- **Triagem em texto gerado de raiz:** antes de devolver texto gerado de raiz, distinguir falhas de norma ou de consistência interna (**Erro**) de avisos factuais — números, dotações, metas e datas não confirmados por fonte primária (**Não verificado**); nunca proibir automaticamente variantes documentadas nem preferências editoriais (**Aviso**).

## Padrões de estilo a evitar (aviso editorial, não erro automático)

Aplicar como **aviso** de revisão em textos de imprensa, ensaio e divulgação, salvo indicação em contrário do utilizador:

- **Muletas e fórmulas gastas:** «como se sabe», «recorde-se», «registe-se», «saliente-se», «em última análise», «note-se que», «na medida em que», «por parte de», «no sentido de», «sendo que».
- **Chavões:** «ilustre visitante», «numeroso público presente», «perda irreparável», «última morada», «acalorada discussão», «sexo forte» / «sexo fraco», «tenra idade», «mar de gente», «infausto acontecimento».
- **Pleonasmos e redundâncias:** «ambos os dois», «consenso geral», «testemunha presencial», «sair para fora», «entrar para dentro», «subir para cima», «monopólio exclusivo», «principal protagonista», «breve alocução».
- **Palavras vicárias:** «tal», «coisa», «isso», sobretudo na abertura do período; usar «ladrão» apenas de quem roubou de facto.
