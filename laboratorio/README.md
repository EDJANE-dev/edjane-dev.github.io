# CAETRIX · Laboratório de gestão

[Abrir painel e questões](https://edjane-dev.github.io/laboratorio/)

Um salão começa com sete kits e consome um por atendimento. O aviso de reposição aparece abaixo de cinco kits. Os três atendimentos são fictícios. O saldo direto não considera gastos fixos, impostos ou mão de obra.

## Reproduzir

Na pasta laboratorio, execute com Python 3.10 ou superior e a biblioteca padrão.

```sh
python -m unittest -v
python beauty.py
python -m http.server 8000 --bind 127.0.0.1
```

Acesse http://127.0.0.1:8000/ para carregar o CSV. O exemplo usa SQLite em memória e recria atendimentos.csv a cada execução. Não registre dados reais. Para experimentar persistência separadamente, use abrir("teste.db") e cadastre o estoque antes de chamar atender.

| Dia | Receita | Custo direto | Saldo direto | Kits restantes |
|---|---:|---:|---:|---:|
| 28/12 | 100,00 | 18,60 | 81,40 | 5 |
| 29/12 | 45,00 | 8,50 | 36,50 | 4 |

A baixa do material e a inclusão do lançamento compartilham uma transação. Se o código se repetir, a baixa é desfeita. O painel lê o CSV gerado, sem conexão direta com o banco. As questões são fixas e não coletam respostas.

## Modelo para Power BI Desktop

Importe atendimentos.csv com separador ponto e vírgula. Nomeie a tabela atendimentos. Use data para dia, texto para codigo e servico e inteiros para os centavos. Crie uma medida por vez.

```dax
Receita = SUM(atendimentos[receita_cent]) / 100
Materiais = SUM(atendimentos[custo_cent]) / 100
Saldo direto = [Receita] - [Materiais]
```

Formate em reais. Monte três cartões, um gráfico de colunas por dia e um filtro de serviço. Com Manicure selecionado, espere R$ 90 de receita e R$ 73 de saldo. Medidas propostas, ainda sem arquivo PBIX.

## Fluxo proposto para Power Automate

Em uma pasta de teste no Outlook, receber apenas mensagens fictícias com anexos PDF. Para cada anexo não embutido, combinar os IDs da mensagem e do anexo como chave. Consultar a tabela Log no Excel antes de salvar. Processar em série para reduzir duplicidades. Salvar no OneDrive com nome exclusivo e registrar chave, nome original, caminho, data e estado. Em falha de gravação, conferir o arquivo antes de tentar novamente.

Critérios de teste: dois anexos homônimos de mensagens diferentes geram dois registros. Reprocessar a mesma mensagem não deve criar outra cópia. Um PDF com erro deve ficar para revisão. O fluxo não está ativado.

## Texto para LinkedIn

O que acontece com o estoque se eu registrar o mesmo atendimento duas vezes?

No laboratório da CAETRIX, usei Python e SQLite para testar esse cenário com dados fictícios. Se o código já existe, a operação é cancelada e o material volta ao estoque. Também dá para comparar dois dias de caixa e resolver três questões no navegador.

https://edjane-dev.github.io/laboratorio/
