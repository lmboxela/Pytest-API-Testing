import requests

url = 'https://reqres.in/api/users'

r = requests.get(url)

print(r.text)