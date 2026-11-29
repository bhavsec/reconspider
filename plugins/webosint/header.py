import requests
import urllib3

urllib3.disable_warnings()


def header(target, port):
    if port == 80:
        scheme = "http://"
    elif port == 443:
        scheme = "https://"
    else:
        print("Couldn't fetch data for the given PORT")
        return
    print('\n[+] Headers :\n')
    try:
        rqst = requests.get(scheme + target, verify=True, timeout=10)
        for k, v in rqst.headers.items():
            print('[+] {} : {}'.format(k, v))
    except Exception as e:
        print('[-] Error : ' + str(e))
