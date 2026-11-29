import os
import re
import webbrowser
import gmplot
import requests
from plugins.api import gmap, ipstack
from plugins.webosint.who.whois import whois_more


def IPHeatmap():
    api_key = ipstack()
    if not api_key:
        print("Add your ipstack api key to plugins/api.py")
        return
    if not gmap():
        print("Add your Google Heatmap api key to plugins/api.py")
        return

    print('''
    1) Trace single IP
    2) Trace multiple IPs''')
    choice = input("OPTIONS >> ").strip()

    if choice == '1':
        IP = input("Enter the IP : ").strip()
        read_single_IP(IP, api_key)
    elif choice == '2':
        IP_file = input("Enter the IP File Location : ").strip().strip('"')
        read_multiple_IP(IP_file, api_key)
    else:
        print("\nError: Please choose an appropriate option")


def read_single_IP(IP, api_key=None):
    if api_key is None:
        api_key = ipstack()
    print('[+]Processing IP: %s ...\n' % IP)
    if not re.match(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$", IP):
        print("Invalid IP Address")
        return
    try:
        r = requests.get("http://api.ipstack.com/" + IP + "?access_key=" + api_key, timeout=15)
        response = r.json()
    except Exception as e:
        print("Error fetching IP details: %s" % e)
        return

    if 'error' in response or 'ip' not in response:
        err_info = response.get('error', {}).get('info', 'API request failed (check ipstack API key)')
        print("Error: %s" % err_info)
        return

    print('')
    print("IP :" + str(response.get('ip', '')))
    print("Location : " + str(response.get('region_name', '')))
    print("Country : " + str(response.get('country_name', '')))
    print("Latitude : %s" % response.get('latitude'))
    print("Longitude : %s" % response.get('longitude'))
    if input("Want More Whois Details (Y/N): ") in ("Y", "y"):
        whois_more(IP)
    lats = response.get('latitude')
    lons = response.get('longitude')
    if lats is not None and lons is not None:
        maps_url = "https://maps.google.com/maps?q=%s,+%s" % (lats, lons)
        print("")
        openWeb = input("Open GPS location in web broser? (Y/N) ")
        if openWeb.upper() == 'Y':
            webbrowser.open(maps_url, new=2)


def read_multiple_IP(IP_file, api_key=None):
    if api_key is None:
        api_key = ipstack()
    lats = []
    lons = []
    try:
        with open(IP_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
        print('[+] Processing.....\n')
        for line in lines:
            m = re.match(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$", line.strip())
            if not m:
                continue
            IP = m.group()
            r = requests.get("http://api.ipstack.com/" + IP + "?access_key=" + api_key, timeout=15)
            response = r.json()
            if response.get('latitude') is not None and response.get('longitude') is not None:
                lats.append(response['latitude'])
                lons.append(response['longitude'])
        if not lats:
            print("No valid coordinates retrieved (check IP file and ipstack API key).")
            return
        heat_map(lats, lons)
    except OSError:
        print("ERROR : File Does not Exist\n")


def heat_map(lats, lons):
    gmap3 = gmplot.GoogleMapPlotter(20.5937, 78.9629, 5)
    gmap3.heatmap(lats, lons)
    gmap3.scatter(lats, lons, '#FF0000', size=50, marker=False)
    gmap3.plot(lats, lons, 'cornflowerblue', edge_width=3.0)
    save_location = input("Enter the location to save file : ").strip().strip('"') or "."
    gmap3.apikey = gmap()
    location = os.path.abspath(os.path.join(save_location, "heatmap.html"))
    gmap3.draw(location)
    print("Heatmap saved at " + location)
    openWeb = input("Open Heatmap in web broser? (Y/N) : ")
    if openWeb.upper() == 'Y':
        webbrowser.open(url="file:///" + location.replace("\\", "/"))
