import requests


def SubDomain(host, port):
    print('[+]Fetching Subdomains of Target...\n')
    url = 'https://www.virustotal.com/vtapi/v2/domain/report'
    params = {
        'apikey': '1af37bfeb7b1628ba10695fb187987a6651793e37df006a5cdf8786b0e4f6453',
        'domain': host,
    }
    try:
        response = requests.get(url, params=params, timeout=15)
        subdomains = response.json()
    except Exception as e:
        print("Error fetching subdomains: %s" % e)
        return

    siblings = subdomains.get('domain_siblings') or subdomains.get('subdomains') or []
    if not siblings:
        print(subdomains.get('verbose_msg', 'No subdomains found'))
        return
    for x in siblings:
        print(x)
