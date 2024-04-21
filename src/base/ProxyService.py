import random


def get_proxy(proxy_from="DEFAULT"):
    print(f"getting new Proxy{proxy_from}")
    random_proxy_index = random.randint(0, 9)
    random_proxy_index_india = random.randint(0, 6)
    proxy_list_default = [
        {"username": 1, "port": 9052},
        {"username": 10, "port": 9053},
        {"username": 9, "port": 9054},
        {"username": 8, "port": 9055},
        {"username": 7, "port": 9056},
        {"username": 6, "port": 9057},
        {"username": 5, "port": 9058},
        {"username": 4, "port": 9059},
        {"username": 3, "port": 9060},
        {"username": 2, "port": 9061}

    ]

    proxy_list_india = [
        {"username": 11, "port": 9070},
        {"username": 17, "port": 9076},
        {"username": 16, "port": 9075},
        {"username": 15, "port": 9074},
        {"username": 14, "port": 9073},
        {"username": 13, "port": 9072},
        {"username": 12, "port": 9071}

    ]
    username = None
    port = None
    if proxy_from == "DEFAULT":
        username = proxy_list_default[random_proxy_index]["username"]
        port = proxy_list_default[random_proxy_index]["port"]
    if proxy_from == "INDIA":
        username = proxy_list_india[random_proxy_index_india]["username"]
        port = proxy_list_india[random_proxy_index_india]["port"]

    return {
        'http': f'socks5h://user{username}:password@localhost:{port}',
        'https': f'socks5h://user{username}:password@localhost:{port}'
    }
