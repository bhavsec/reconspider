import os
import subprocess
import sys
import zipfile
from setuptools import find_packages, setup

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Shodan.io API (https://developer.shodan.io/api)
SHODAN_API_KEY = "e9SxSRCE1xDNS4CzyWzOQTUoE55KB9HX"

# NumVerify API (https://numverify.com/documentation)
NUMVERIFY_API_KEY = "ecf584dd7bccdf2c152fdf3f5595ba20"

# IP Stack API (https://ipstack.com/documentation)
IPSTACK_API_KEY = "406792616a740641c6a0588a0ee1c509"

# Google Maps API (https://developers.google.com/maps/documentation/places/web-service/get-api-key)
GMAP_API_KEY = "AIzaSyBY9Rfnjo3UWHddicUrwHCHY37OoqxI478"

INSTALL_REQUIRES = [
    "shodan",
    "requests",
    "prompt_toolkit",
    "wget",
    "beautifulsoup4",
    "click",
    "urllib3",
    "IP2Proxy",
    "paramiko",
    "h8mail",
    "python-nmap",
    "pythonping",
    "python-whois",
    "gmplot",
    "pillow",
    "lxml",
    "tweepy",
]


def write_api_configs():
    config_path = os.path.join(BASE_DIR, "core", "config.py")
    with open(config_path, "w", encoding="utf-8") as fout:
        fout.write(f'shodan_api = "{SHODAN_API_KEY}"\n')

    api_path = os.path.join(BASE_DIR, "plugins", "api.py")
    with open(api_path, "w", encoding="utf-8") as fout:
        fout.write("def phoneapis():\n")
        fout.write(f'    api = "{NUMVERIFY_API_KEY}"\n')
        fout.write("    return str(api)\n\n")
        fout.write("def ipstack():\n")
        fout.write(f'    api = "{IPSTACK_API_KEY}"\n')
        fout.write("    return str(api)\n\n")
        fout.write("def gmap():\n")
        fout.write(f'    api = "{GMAP_API_KEY}"\n')
        fout.write("    return str(api)\n")


def setup_ip2proxy_db():
    plugins_dir = os.path.join(BASE_DIR, "plugins")
    zip_path = os.path.join(plugins_dir, "IP2PROXY-LITE-PX8.BIN.ZIP")
    bin_path = os.path.join(plugins_dir, "IP2PROXY-LITE-PX8.BIN")

    if os.path.exists(bin_path):
        return

    if not (os.path.exists(zip_path) and zipfile.is_zipfile(zip_path)):
        try:
            import wget
        except ImportError:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "wget"])
            import wget

        # ip2 Location Database (https://lite.ip2location.com/database/px8-ip-proxytype-country-region-city-isp-domain-usagetype-asn-lastseen?lang=en_US)
        url = "https://www.ip2location.com/download?token=hg5uYe2Jvri4R7P1j8b71Pk8dnvIU2M6A9jz2tvcVtGx8ZK2UPQgzr6Hk3cV68oH&file=PX8LITEBIN"
        print("\nDownloading IP2PROXY-LITE-PX8.BIN.ZIP...")
        wget.download(url, out=zip_path)
        print("\nDownload Finished")

    if os.path.exists(zip_path) and zipfile.is_zipfile(zip_path):
        print("\nExtracting IP2PROXY-LITE-PX8.BIN...")
        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            zip_ref.extract("IP2PROXY-LITE-PX8.BIN", plugins_dir)
    else:
        print(
            "\nWarning: IP2PROXY-LITE-PX8.BIN.ZIP is missing or invalid. "
            "Download PX8 LITE BIN from https://lite.ip2location.com and extract it to plugins/."
        )


def run_direct_install():
    write_api_configs()
    subprocess.check_call([sys.executable, "-m", "pip", "install", *INSTALL_REQUIRES])
    setup_ip2proxy_db()
    print("\nInstallation Successful")
    print(
        "\n\nNote: APIs included in ReconSpider are FREE and have limited & restricted usage per month. "
        "Please update the current APIs with new API keys in setup.py and re-install once done."
    )
    print(
        "\nWarning: Not updating the APIs can result in not showing the expected output or may show errors."
    )


if __name__ == "__main__":
    if len(sys.argv) == 1 or (len(sys.argv) == 2 and sys.argv[1] == "install"):
        run_direct_install()
    else:
        write_api_configs()
        setup_ip2proxy_db()
        setup(
            name="ReconSpider",
            version="1.0.7",
            description="Most Advanced OSINT Framework",
            url="https://github.com/bhavsec/reconspider/",
            author="BhavKaran (bhavsec.com)",
            author_email="bhavsec@gmail.com",
            license="GPL-3.0",
            packages=find_packages(),
            py_modules=["reconspider"],
            install_requires=INSTALL_REQUIRES,
        )
