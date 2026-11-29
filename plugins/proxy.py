import os
import re
import IP2Proxy
import requests
from plugins.api import ipstack
from plugins.webosint.who.whois import whois_more


def ip2Proxy(IP):
    if re.match(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$", IP):
        bin_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "IP2PROXY-LITE-PX8.BIN")
        if not os.path.exists(bin_path):
            print("Error: IP2PROXY-LITE-PX8.BIN missing. Run `py setup.py install` first.")
            return
        db = IP2Proxy.IP2Proxy()
        db.open(bin_path)
        record = db.get_all(IP)
        db.close()
        if record['is_proxy'] != 0:
            print("Proxy: Enabled")
            print("Proxy Type:" + str(record['proxy_type']))
            print("Country Code:" + str(record['country_short']))
            print("Country:" + str(record['country_long']))
            print("Region Name:" + str(record['region']))
            print("City:" + str(record['city']))
            print("Isp:" + str(record['isp']))
            print("Domain:" + str(record['domain']))
            print("Usage:" + str(record['usage_type']))
            print("ASN:" + str(record['asn']))
            print("Name:" + str(record['as_name']))
            api_key = ipstack()
            if api_key:
                try:
                    r = requests.get("http://api.ipstack.com/" + IP + "?access_key=" + api_key, timeout=15)
                    response = r.json()
                    if 'latitude' in response and 'longitude' in response:
                        lats = response['latitude']
                        lons = response['longitude']
                        print("Latitude : %s" % lats)
                        print("Longitude : %s" % lons)
                        if lats and lons:
                            url = "https://maps.google.com/maps?q=%s,+%s" % (lats, lons)
                            print("Google Map Link :" + url)
                except Exception:
                    pass
            if input("Want More Whois Details (Y/N):") in ["Y", "y"]:
                whois_more(IP)
        else:
            print("IP does not use any Proxy or VPN")
    else:
        print("\nEnter a Valid IP Address")
    print("")
