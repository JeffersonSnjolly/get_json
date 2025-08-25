import json
from urllib.request import urlopen

#http://vimeo.com/api/v2/video/57733101.json

response = urlopen("http://vimeo.com/api/v2/video/57733101.json").read().decode('utf8')
dados = json.loads(response)[0]

print(f"Titulo: {dados['title']}")
print(f"URL: {dados['url']}")
print(f"Duração: {dados['duration']}")
print(f"Duração: {dados['stats_number_of_plays']}")