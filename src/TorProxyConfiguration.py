import subprocess
import sys
import requests

from src.TorIpChange import TorIPChanger


def configure_privoxy(tor_socks_address):
    """Configures Privoxy to forward requests to the Tor network."""
    privoxy_config_path = "/etc/privoxy/config"
    try:
        with open(privoxy_config_path, 'a') as config_file:
            config_file.write(f"\nforward-socks5 / {tor_socks_address} .\n")
        print("Privoxy configured to forward requests to Tor.")
    except Exception as e:
        print(f"Error: Unable to modify Privoxy configuration file. {e}")
        sys.exit(1)


def start_tor_service():
    """Starts the Tor service."""
    subprocess.run(['sudo', 'service', 'tor', 'start'])
    print("Tor service has been started.")


def start_privoxy_service():
    """Starts the Privoxy service."""
    subprocess.run(['sudo', 'service', 'privoxy', 'start'])
    print("Privoxy service has been started.")


def make_request_through_tor(url, params, password, headers):
    """Makes an HTTP request through the Tor network using Privoxy."""
    proxies = {
        'http': 'socks5h://127.0.0.1:9050',
        'https': 'socks5h://127.0.0.1:9050'
    }
    try:
        response = requests.get(url, headers=headers, params=params, proxies=proxies)
        return response
    except requests.exceptions.RequestException as e:
        print(f"Error making request through Tor: {e}")


def change_tor_ip_address(password):
    """Changes the IP address used by the Tor network."""
    try:
        TorIPChanger(tor_password=password, tor_port=9051, local_http_proxy='127.0.0.1:8118').get_new_ip()
    except Exception as e:
        print(f"Error changing Tor IP address: {e}")


def stop_tor_service():
    """Stops the Tor service."""
    subprocess.run(['sudo', 'service', 'tor', 'stop'])
    print("Tor service has been stopped.")


def main(password):
    """Main function to configure and start Tor and Privoxy services."""
    # Display Tor and Privoxy versions
    subprocess.run(['tor', '--version'])
    subprocess.run(['privoxy', '--version'])

    # Start Tor and Privoxy services
    start_tor_service()
    start_privoxy_service()


if __name__ == "__main__":
    main("YourTorPasswordHere")
