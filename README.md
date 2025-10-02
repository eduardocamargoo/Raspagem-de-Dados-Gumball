# Raspagem-de-Dados-Gumball
Atividade pratica de raspagem de dados com banco de dados da internet 
import requests
from bs4 import BeautifulSoup
import time
import csv

start_url = 'https://gumball.fandom.com/pt-br/wiki/Categoria:Personagens'

todos_os_personagens = []

current_url = start_url

print("Iniciando a raspagem da Fandom Wiki de Gumball...")

while current_url:
    try:
        print(f"Raspando página: {current_url}")
        
        response = requests.get(current_url)
        response.raise_for_status() 
        soup = BeautifulSoup(response.text, 'html.parser')

       
        links_personagens = soup.find_all('a', class_='category-page__member-link')

       
        for link in links_personagens:
            nome = link.get_text(strip=True)
            if nome:
                todos_os_personagens.append(nome)
        
       
        next_button = soup.find('a', class_='category-page__pagination-next')

       
        if next_button and next_button.has_attr('href'):
            current_url = next_button['href']
        else:
            print("Não há mais páginas. Finalizando a coleta.")
            current_url = None # Encerra o loop while

       
        time.sleep(1)

    except requests.exceptions.RequestException as e:
        print(f"Erro de rede ao acessar {current_url}: {e}")
        break
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")
        break


print(f"\nColeta finalizada! Total de {len(todos_os_personagens)} personagens encontrados.")


personagens_unicos = sorted(list(set(todos_os_personagens)))

print(f"Total de {len(personagens_unicos)} personagens únicos.")

if personagens_unicos:
    print("Salvando a lista de personagens em 'personagens_gumball.csv'...")
    with open('personagens_gumball.csv', 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        writer.writerow(['Nome do Personagem'])
      
        for personagem in personagens_unicos:
            writer.writerow([personagem])
    print("Arquivo salvo com sucesso!")
