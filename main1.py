import requests


def fetch_url(url, proxy_port, username):
    proxies = {
        'http': f'socks5h://user{username}:password@localhost:{proxy_port}',
        'https': f'socks5h://user{username}:password@localhost:{proxy_port}'
    }
    try:
        response = requests.get(url, proxies=proxies)
        return response.json()  # Assuming the endpoint returns JSON
    except requests.RequestException as e:
        return str(e)


# Use unique usernames for each request to enforce different circuits
url = "http://httpbin.org/ip"
proxy_ports = [9050, 9052, 9053, 9054, 9055, 9056, 9057, 9058, 9059, 9060, 9061]
usernames = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]  # Unique user identifier for each SOCKS auth

results = [fetch_url(url, port, user) for port, user in zip(proxy_ports, usernames)]
for result in results:
    print(result)
