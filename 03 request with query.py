import requests

payload = {'key1': 'value1', 'key2': 'value2'}
r = requests.get('https://httpbin.org/get', params=payload)
print(r.status_code)
print(r.headers.get("Content-Type"))
print(r.text[:200])
print(r.json(),type(r.json()))
# "https://httpbin.org/get?key1=value1&key2=value2"