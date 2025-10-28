Coletor de Personagens da Fandom Wiki "O Incrível Mundo de Gumball"

2. Objetivo
O objetivo principal deste projeto é desenvolver um script de web scraping em Python para extrair, de forma automatizada, uma lista completa de todos os personagens listados na Fandom Wiki em português de "O Incrível Mundo de Gumball". O script deve gerar um arquivo de dados limpo e estruturado (.csv) contendo os nomes de todos os personagens encontrados.

3. Fonte dos Dados
Site: Fandom Wiki - O Incrível Mundo de Gumball

URL Inicial: https://gumball.fandom.com/pt-br/wiki/Categoria:Personagens

4. Tecnologias e Bibliotecas Utilizadas
Linguagem: Python 3

Bibliotecas Principais:

requests: Utilizada para realizar as requisições HTTP (método GET) e obter o conteúdo HTML de cada página da categoria.

BeautifulSoup (da bs4): Biblioteca essencial para fazer o parsing (análise) do documento HTML. Foi usada para navegar pela estrutura do site e localizar os elementos de interesse através de suas tags e classes CSS.

csv: Módulo nativo do Python, utilizado para escrever os dados coletados em um arquivo formatado como Comma-Separated Values (CSV).

time: Utilizado para implementar uma pausa (time.sleep) entre as requisições, uma prática de politeness (polidez) fundamental para não sobrecarregar o servidor do site-alvo.

5. Metodologia e Funcionamento
O script foi projetado para lidar com um desafio comum em web scraping: a paginação. A lista de personagens não está em uma única página, mas distribuída por várias.

O fluxo de execução do script é o seguinte:

Início: O script inicia definindo a URL da primeira página (start_url) e uma lista vazia (todos_os_personagens) para armazenar os nomes.

Loop de Coleta: O script entra em um loop while que continua executando enquanto houver uma "próxima página" para visitar.

Requisição e Análise: Em cada iteração do loop, o script:

Faz uma requisição GET para a current_url usando requests.

Cria um objeto BeautifulSoup a partir do texto da resposta (response.text).

Extração de Dados: Utilizando os seletores CSS inspecionados no navegador, o script localiza todos os elementos <a> (links) que possuem a classe category-page__member-link. O texto de cada um desses links (o nome do personagem) é extraído e adicionado à lista todos_os_personagens.

Gestão de Paginação: Após extrair os dados da página atual, o script procura pelo elemento <a> com a classe category-page__pagination-next, que corresponde ao botão "Próximo".

Se encontrado: O script extrai o atributo href (o link) deste botão e o define como a current_url para a próxima iteração do loop.

Se não encontrado: Significa que o script chegou à última página. A current_url é definida como None, e o loop while é encerrado.

Pausa (Politeness): Uma pausa de 1 segundo é acionada ao final de cada loop para evitar o envio de requisições em excesso ao servidor.

6. Resultado (Output)
Ao final da execução, o script realiza dois passos de limpeza de dados:

Remove quaisquer nomes duplicados (convertendo a lista para um set e depois de volta para list).

Ordena a lista final alfabeticamente.

O resultado é salvo em um arquivo chamado personagens_gumball.csv.
