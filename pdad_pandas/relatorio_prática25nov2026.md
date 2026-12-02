# Relatório: explorando a PDAD 2024 com pandas (prática de 25/11/2026)

Base: `moradores_parcial.csv`, com 99 moradores de 32 domicílios em 24 localidades. Os nomes das RAs vêm do dicionário de variáveis (anexo 1).

**1. Quais três RAs têm maior e quais têm menor renda média ponderada?**

As três maiores são Park Way (R$ 18.000,00), Taguatinga (R$ 10.000,00) e Cruzeiro (R$ 3.288,27). Na outra ponta, sete RAs do DF empatam com renda média ponderada de R$ 0,00: Plano Piloto, Sobradinho, Santa Maria, Recanto das Emas, Varjão, Itapoã e Vicente Pires. O mesmo acontece com os municípios goianos de Padre Bernardo e Cristalina. Nessas localidades, todos os adultos com renda informada declararam renda zero. Águas Claras, Planaltina, Jardim Botânico, Fercal, Área Rural e Luziânia (GO) não têm nenhuma renda informada no recorte.

**2. Qual a diferença entre contar linhas e somar pesos?**

Contar linhas mostra quantas pessoas foram entrevistadas (a amostra). Somar `peso_mor` estima quantas pessoas elas representam (a população). Alexânia (GO) tem 7 moradores entrevistados, que representam 92 pessoas. Águas Claras tem só 4 entrevistados, mas eles representam 948 pessoas. As médias também mudam: a renda média dos adultos é R$ 1.418,80 contando linhas e R$ 1.946,65 com pesos.

**3. Que limitação do arquivo parcial impede tirar conclusões sobre o DF inteiro?**

O arquivo traz só as primeiras 99 linhas da base, sem sorteio. São poucos domicílios por localidade, às vezes um só, então a "renda média da RA" é a renda de uma família. O Plano Piloto aparece com renda R$ 0, o que não tem sentido para a RA. Somados, os pesos representam apenas ~6 mil pessoas, e o recorte mistura RAs do DF com municípios de Goiás (18 dos 99 moradores).

**4. Como você explicaria um `groupby` para um estudante do ensino médio?**

É como separar as provas da escola em pilhas, uma por turma, calcular a média de cada pilha e montar uma tabela com uma linha por turma. O `groupby("localidade")["renda_ind"].mean()` separa os moradores por RA e calcula a renda média de cada uma.
