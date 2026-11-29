# -*- coding: utf-8 -*-
from __future__ import unicode_literals

import sys
from plugins.censys import censys_ip
from plugins.dnsdump import dnsmap
from plugins.honeypot import honeypot
from plugins.shodan_io import shodan_host
from plugins.domain import domain
from plugins.Phonenumber import Phonenumber
from plugins.reverseimagesearch import reverseimagesearch
from plugins.metadata import gps_analyzer
from plugins.macaddress import MacAddressLookup
from plugins.ipaddress import IPHeatmap
from plugins.torrent import torrent
from plugins.proxy import ip2Proxy
from plugins.maildb import maildb
from plugins.Username import user
from core.updater import update
from prompt_toolkit import prompt
from reconspider import menu


def safe_prompt(message):
    if sys.stdin is not None and sys.stdin.isatty():
        try:
            return prompt(message)
        except (KeyboardInterrupt, EOFError):
            raise
        except Exception:
            pass
    return input(message)


def repl():  # Read–eval–print loop
    while True:
        print(menu())
        user_input = safe_prompt("\nReconspider >> ").strip()
        if len(user_input) == 0:
            print("\n")
            continue
        try:
            choice = int(user_input)
        except ValueError:
            print("\n")
            continue

        if choice == 1:
            ip = safe_prompt("IP >> ").strip()
            if ip:
                shodan_host(ip)
                censys_ip(ip)

        elif choice == 2:
            while True:
                host = safe_prompt("HOST (URL / IP) >> ").strip()
                port = safe_prompt("PORT >> ").strip()
                try:
                    if port == "":
                        port = 80
                    elif int(port) not in [80, 443]:
                        print("Invalid port - Available(80,443)")
                        continue
                except ValueError:
                    port = 80
                break
            if host:
                domain(host, int(port))

        elif choice == 3:
            ph = safe_prompt("PHONE NUMBER (with CountryCode example) >> ").strip()
            if ph:
                Phonenumber(ph)

        elif choice == 4:
            dnsmap_inp = safe_prompt("DNS MAP (URL) >> ").strip()
            if dnsmap_inp:
                dnsmap(dnsmap_inp)

        elif choice == 5:
            img_path = safe_prompt("Metadata (PATH) >> ").strip().strip('"')
            if img_path:
                gps_analyzer(img_path)

        elif choice == 6:
            img = safe_prompt("REVERSE IMAGE SEARCH (PATH) >> ").strip().strip('"')
            if img:
                reverseimagesearch(img)

        elif choice == 7:
            hp_inp = safe_prompt("HONEYPOT (IP) >> ").strip()
            if hp_inp:
                honeypot(hp_inp)

        elif choice == 8:
            mac = safe_prompt("MAC ADDRESS LOOKUP (Eg:08:00:69:02:01:FC) >> ").strip()
            if mac:
                MacAddressLookup(mac)

        elif choice == 9:
            IPHeatmap()

        elif choice == 10:
            IP = safe_prompt("IPADDRESS (Eg:192.168.1.1) >> ").strip()
            if IP:
                torrent(IP)

        elif choice == 11:
            print("\n1.Facebook \n2.Twitter \n3.Instagram\n")
            username = safe_prompt("Username >> ").strip()
            sub_choice = safe_prompt("choice >> ").strip()
            if username and sub_choice:
                user(sub_choice, username)

        elif choice == 12:
            IP = safe_prompt("IPADDRESS (Eg:192.168.1.1) >> ").strip()
            if IP:
                ip2Proxy(IP)

        elif choice == 13:
            web = safe_prompt("DOMAIN (Eg:intercom.io) >> ").strip()
            if web:
                maildb(web)

        elif choice == 99:
            update()

        elif choice == 0:
            print("\nBye, See ya again..")
            return


def run():
    try:
        repl()
    except (KeyboardInterrupt, EOFError):
        print("\nBye, See ya again..")


if __name__ == "__main__":
    run()
