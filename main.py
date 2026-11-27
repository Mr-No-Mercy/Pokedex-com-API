#importar o arquivo txt do drive

from google.colab import drive
drive.mount('/content/drive')

!pip install request
import requests
import json
from pathlib import Path

lista_suprema = []

pasta_pokemons = "/content/drive/MyDrive/Python/pokemons1.txt"

#variáveis de verificação de quem tem o maior em cada stat
maior_hp = 0
pokemon_maior_hp = ""

maior_ataque = 0
pokemon_maior_ataque = ""

maior_defesa = 0
pokemon_maior_defesa = ""

maior_sp_ataque = 0
pokemon_maior_spatt = ""

maior_sp_defesa = 0
pokemon_maior_spdef = ""

maior_velocidade = 0
pokemon_maior_vel = ""

#funçao que abre um arquivo
def ler_pokelist(nome_lista):
  with open(nome_lista, 'r',encoding='utf-8-sig' ) as poke_arquivo:
    poke_conteudo = poke_arquivo.read()

  poke_list = poke_conteudo.splitlines()

  return poke_list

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

def salvar_arquivo(ficha, qual_pokemon):
  pasta_tipo = ficha["tipo"][1]

  nome_arquivo = f"{qual_pokemon}.json"
  caminho_final = Path("pokedex") / pasta_tipo / nome_arquivo

  caminho_final.parent.mkdir(parents=True, exist_ok=True)

  texto_json = json.dumps(ficha, indent=4)
  caminho_final.write_text(texto_json)

#Fluxo principal do codigo
poke_list = ler_pokelist(pasta_pokemons)

print(f"essa é a lista de pokémons {poke_list}")

for cada_pokemon in poke_list:

  ficha_do_pokemon = buscar_ficha_pokemon(cada_pokemon)

  lista_suprema.append(ficha_do_pokemon)

  salvar_arquivo(ficha_do_pokemon, cada_pokemon)

  stats = ficha_do_pokemon["stats"]

  #Verificação de quem tem o maior valor em cada status
  if stats["hp"] > maior_hp:
    maior_hp = stats["hp"]
    pokemon_maior_hp = cada_pokemon

  if stats["ataque"] > maior_ataque:
    maior_ataque = stats["ataque"]
    pokemon_maior_ataque = cada_pokemon

  if stats["defesa"] > maior_defesa:
    maior_defesa = stats["defesa"]
    pokemon_maior_defesa = cada_pokemon

  if stats["sp ataque"] > maior_sp_ataque:
    maior_sp_ataque = stats["sp ataque"]
    pokemon_maior_spatt = cada_pokemon

  if stats["sp defesa"] > maior_sp_defesa:
    maior_sp_defesa = stats["sp defesa"]
    pokemon_maior_spdef = cada_pokemon

  if stats["velocidade"] > maior_velocidade:
    maior_velocidade = stats["velocidade"]
    pokemon_maior_vel = cada_pokemon

#print(lista_suprema)
print(f"O {pokemon_maior_hp} tem o maior HP")
print(f"O {pokemon_maior_ataque} tem o maior Ataque")
print(f"O {pokemon_maior_defesa} tem a maior Defesa")
print(f"O {pokemon_maior_spatt} tem o maior Sp. Ataque")
print(f"O {pokemon_maior_spdef} tem a maior Sp. Defesa")
print(f"O {pokemon_maior_vel} tem a maior Velocidade")