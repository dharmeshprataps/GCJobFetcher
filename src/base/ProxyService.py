import random


def get_proxy():
    print("getting new Proxy")
    random_proxy_index = random.randint(0, 9)
    proxy_list = [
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

    username = proxy_list[random_proxy_index]["username"]
    port = proxy_list[random_proxy_index]["port"]

    return {
        'http': f'socks5h://user{username}:password@localhost:{port}',
        'https': f'socks5h://user{username}:password@localhost:{port}'
    }