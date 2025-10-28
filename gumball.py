import requests
from bs4 import BeautifulSoup
import time
import csv

# URL inicial da categoria de personagens
start_url = 'https://gumball.fandom.com/pt-br/wiki/Categoria:Personagens'

# Lista para armazenar todos os nomes de personagens de todas as páginas
todos_os_personagens = []

# A URL que será raspada em cada iteração do loop
current_url = start_url

print("Iniciando a raspagem da Fandom Wiki de Gumball...")

# Loop que continuará enquanto houver uma próxima página para raspar
while current_url:
    try:
        print(f"Raspando página: {current_url}")
        
        # 1. Fazer a requisição para a página atual
        response = requests.get(current_url)
        response.raise_for_status() # Garante que a requisição foi bem-sucedida

        # 2. Criar o objeto BeautifulSoup para analisar o HTML
        soup = BeautifulSoup(response.text, 'html.parser')

        # 3. Encontrar os links dos personagens na página
        # Inspecionando o site, vemos que os links dos personagens têm a classe 'category-page__member-link'
        links_personagens = soup.find_all('a', class_='category-page__member-link')

        # Extrair o texto (nome) de cada link e adicionar à nossa lista principal
        for link in links_personagens:
            nome = link.get_text(strip=True)
            if nome: # Garante que não adicionamos strings vazias
                todos_os_personagens.append(nome)
        
        # 4. Encontrar o link da próxima página
        # O botão "Próximo" tem a classe 'category-page__pagination-next'
        next_button = soup.find('a', class_='category-page__pagination-next')

        # Atualiza a current_url para a próxima página ou encerra o loop se não houver mais
        if next_button and next_button.has_attr('href'):
            current_url = next_button['href']
        else:
            print("Não há mais páginas. Finalizando a coleta.")
            current_url = None # Encerra o loop while

        # 5. Pausa educada para não sobrecarregar o servidor
        time.sleep(1) # Espera 1 segundo antes de fazer a próxima requisição

    except requests.exceptions.RequestException as e:
        print(f"Erro de rede ao acessar {current_url}: {e}")
        break
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")
        break

# --- Processamento e Salvamento dos Dados ---
print(f"\nColeta finalizada! Total de {len(todos_os_personagens)} personagens encontrados.")

# Remover duplicatas (caso existam) e ordenar alfabeticamente
personagens_unicos = sorted(list(set(todos_os_personagens)))

print(f"Total de {len(personagens_unicos)} personagens únicos.")

# Salvar a lista em um arquivo CSV
if personagens_unicos:
    print("Salvando a lista de personagens em 'personagens_gumball.csv'...")
    with open('personagens_gumball.csv', 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        # Escreve o cabeçalho
        writer.writerow(['Nome do Personagem'])
        # Escreve cada personagem em uma nova linha
        for personagem in personagens_unicos:
            writer.writerow([personagem])
    print("Arquivo salvo com sucesso!")