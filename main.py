import requests
import json
from pathlib import Path

lista_suprema = []

#Pegar os pokemons do arquivo txt
pasta_pokemons = "pokemons.txt"

#Lista dos stats
lista_stats = ["hp", "ataque", "defesa", "sp ataque", "sp defesa", "velocidade"]

#funçao que abre um arquivo
def ler_pokelist(nome_lista):
  with open(nome_lista, 'r',encoding='utf-8-sig' ) as poke_arquivo:
    poke_conteudo = poke_arquivo.read()

  poke_list = poke_conteudo.splitlines()

  return poke_list

#Função que pesquisa na API
def buscar_ficha_pokemon(nome_do_pokemon):

  url = f"https://pokeapi.co/api/v2/pokemon/{nome_do_pokemon.lower()}"
  resposta = requests.get(url)

  dados = resposta.json()

  #Extração de dados
  tipos = [t["type"]["name"] for t in dados["types"]]

  nomes = dados["name"]

  tipos.insert(0, cada_pokemon)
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
  pasta_tipo = ficha["tipo"][1]

  nome_arquivo = f"{qual_pokemon}.json"
  caminho_final = Path("pokedex") / pasta_tipo / nome_arquivo

  caminho_final.parent.mkdir(parents=True, exist_ok=True)

  texto_json = json.dumps(ficha, indent=4)
  caminho_final.write_text(texto_json)

#Comparaçao dos status
def verificar_status(lista_pokemons, stat):
  pokemon_maior_stat = max(lista_pokemons, key=lambda item: item["stats"][stat] )
  maior_valor = pokemon_maior_stat["stats"][stat ]
  nome_pokemon = pokemon_maior_stat['nome']

  return (nome_pokemon, maior_valor)

#Fluxo principal do codigo
poke_list = ler_pokelist(pasta_pokemons)

print(f"essa é a lista de pokémons {poke_list}")

for cada_pokemon in poke_list:

  ficha_do_pokemon = buscar_ficha_pokemon(cada_pokemon)

  lista_suprema.append(ficha_do_pokemon)

  salvar_arquivo(ficha_do_pokemon, cada_pokemon)

  stats = ficha_do_pokemon["stats"]

for cada_status in lista_stats:
  resultado = verificar_status (lista_suprema, cada_status)

  print(f"O {resultado[0]} tem o maior status de {cada_status}")


#print(lista_suprema)