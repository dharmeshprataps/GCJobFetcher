import requests
from stem import Signal
from stem.control import Controller


class TorIPChanger:
    def __init__(self, tor_password, tor_port, local_http_proxy):
        self.tor_password = tor_password
        self.tor_port = tor_port
        self.local_http_proxy = local_http_proxy

    @staticmethod
    def get_current_ip_address_and_location_through_tor():
        proxies = {
            'http': 'socks5h://127.0.0.1:9050',
            'https': 'socks5h://127.0.0.1:9050'
        }
        response = requests.get('http://ip-api.com//json', proxies=proxies)
        data = response.json()
        ip_address = data['query']
        location = data['city'] + ', ' + data['region'] + ', ' + data['country']
        print(ip_address, location)

    def get_new_ip(self):
        with Controller.from_port(port=self.tor_port) as controller:
            controller.authenticate(password=self.tor_password)
            controller.signal(Signal.NEWNYM)

        self.get_current_ip_address_and_location_through_tor()
