import re
import socket
import whois
from pythonping import ping


def _resolve_target(target):
    try:
        getweb = str(ping(target, count=1, timeout=2))
        ip = re.compile(
            r'(([2][5][0-5]\.)|([2][0-4][0-9]\.)|([0-1]?[0-9]?[0-9]\.)){3}'
            + r'(([2][5][0-5])|([2][0-4][0-9])|([0-1]?[0-9]?[0-9]))'
        )
        match = ip.search(getweb)
        if match:
            return True
    except Exception:
        pass
    try:
        socket.gethostbyname(target)
        return True
    except socket.error:
        return False


def whoami(target, post):
    if _resolve_target(target):
        try:
            w = whois.whois(target)
        except Exception as e:
            print("Whois lookup error: %s" % e)
            return
        print("Domain Name:" + str(w.get('domain_name')))
        print("Register:" + str(w.get('registrar')))
        print("Whois Server:" + str(w.get('whois_server')))
        print("Server:" + str(w.get('name_servers')))
        print("Emails:" + str(w.get('emails')))
        org = w.get('org') if 'org' in w else w.get('organization')
        print("Organisation:" + str(org))
        print("Address:" + str(w.get('address')))
        print("City:" + str(w.get('city')))
        print("State:" + str(w.get('state')))
        print("Zipcode:" + str(w.get('zipcode')))
        print("Country:" + str(w.get('country')))
    else:
        print("Unable to resolve target: %s" % target)
