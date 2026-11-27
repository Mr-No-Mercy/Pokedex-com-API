import requests
import json
from pathlib import Path

lista_suprema = []

#define o caminho do arquivo de pokemons.
pasta_pokemons = "pokemons.txt"

#Lista dos stats
lista_stats = ["hp", "ataque", "defesa", "sp ataque", "sp defesa", "velocidade"]

#funçao que abre um arquivo
def ler_pokelist(nome_lista):
  #abre o arquivo em modo leitura
  with open(nome_lista, 'r',encoding='utf-8-sig' ) as poke_arquivo:
    poke_conteudo = poke_arquivo.read() # guarda o conteudo do arquivo

  poke_list = poke_conteudo.splitlines() #tira as quebras de linha

  return poke_list

#Função que pesquisa na API
def buscar_ficha_pokemon(nome_do_pokemon):

  url = f"https://pokeapi.co/api/v2/pokemon/{nome_do_pokemon.lower()}"
  resposta = requests.get(url) #guarda a resposta da requisiçao.

  #verifica se a requisição foi bem sucedida, caso contrário, levanta uma exceção.
  resposta.raise_for_status()

  dados = resposta.json() #transforma a resposta em um dicionario json.

  #Extração de dados
  #cria uma lista com os tipos do pokemon, percorrendo os dados do json e pegando o nome do tipo.
  tipos = [t["type"]["name"] for t in dados["types"]]

  nomes = dados["name"]

  tipos.insert(0, cada_pokemon) #adiciona o nome do pokemon de acordo com sua lista de tipos.
  print(tipos)

  peso = dados["weight"]
  altura = dados["height"]
  hp = dados["stats"][0]["base_stat"]
  ataque = dados["stats"][1]["base_stat"]
  defesa = dados["stats"][2]["base_stat"]
  sp_ataque = dados["stats"][3]["base_stat"]
  sp_defesa = dados["stats"][4]["base_stat"]
  velocidade = dados["stats"][5]["base_stat"]

  #Armazenamento de dados
  ficha = {
      "nome": nomes,
      "altura": altura,
      "peso": peso,
      "tipo": tipos,
      "stats": {
          "hp": hp,
          "ataque": ataque,
          "defesa": defesa,
          "sp ataque": sp_ataque,
          "sp defesa": sp_defesa,
          "velocidade": velocidade
      }
  }

  return ficha

#Salvamento de arquivos em json
def salvar_arquivo(ficha, qual_pokemon):
  pasta_tipo = ficha["tipo"][1] #a pasta é o primeiro tipo do pokemon.

  nome_arquivo = f"{qual_pokemon}.json"
  caminho_final = Path("pokedex") / pasta_tipo / nome_arquivo

  #cria a pasta caso não exista.
  caminho_final.parent.mkdir(parents=True, exist_ok=True)

  texto_json = json.dumps(ficha, indent=4) #transforma o dicionario em um texto json formatado.
  caminho_final.write_text(texto_json) #escreve o texto json no arquivo do pokemon.

#Comparaçao dos status
def verificar_status(lista_pokemons, stat):
  #encontra o pokemon com o maior valor do status especificado na lista de pokemons.
  pokemon_maior_stat = max(lista_pokemons, key=lambda item: item["stats"][stat] ) #o parametro key é a chave stats e o valor do stat especificado.
  maior_valor = pokemon_maior_stat["stats"][stat ]
  nome_pokemon = pokemon_maior_stat['nome']

  return (nome_pokemon, maior_valor)

#Fluxo principal do codigo
poke_list = ler_pokelist(pasta_pokemons)

print(f"essa é a lista de pokémons {poke_list}")

#para cada pokemon na lista.
for cada_pokemon in poke_list:

 try:
    #ficha_do_pokemon é o retorno da função buscar_ficha_pokemon da busca de cada pokemon.
    ficha_do_pokemon = buscar_ficha_pokemon(cada_pokemon)

 #exceto caso ocorra um erro de requisição HTTP.
 except requests.exceptions.HTTPError as e:
    print(f"Foi encontrado um erro inesperado na requisição de {cada_pokemon}, {e}")
    continue

 lista_suprema.append(ficha_do_pokemon) #coloca a ficha do pokemon na lista suprema.

 #salva a ficha do pokemon em um arquivo json.
 salvar_arquivo(ficha_do_pokemon, cada_pokemon)

#para cada status na lista.
for cada_status in lista_stats:
  #verifica qual pokemon tem o maior valor do status do loop.
  resultado = verificar_status (lista_suprema, cada_status)

  print(f"O {resultado[0]} tem o maior status de {cada_status}")

#print(lista_suprema)