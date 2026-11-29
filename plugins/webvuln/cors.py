import requests

header1 = None
domain2 = None
header2 = None
domain3 = None
header3 = None


def Cors(host, port):
    if port == 80:
        scheme = 'http://'
    elif port == 443:
        scheme = 'https://'
    else:
        print("Couldn't fetch data for the given PORT")
        return
    print("1. CORS check in Default Host")
    print("2. CORS check in Host's Custom Endpoint")
    print('')
    try:
        choice = int(input('CORS >> ').strip())
    except ValueError:
        choice = 1
    print('')
    cookies = input("Paste the Cookies (If None,then hit enter) : ").strip()
    global header1, domain2, header2, domain3, header3
    domain2 = host + '.evil.com'
    domain3 = host + '%60cdl.evil.com'
    if cookies == '':
        header1 = {'Origin': 'http://evil.com'}
        header2 = {'Origin': scheme + domain2}
        header3 = {'Origin': scheme + domain3}
    else:
        header1 = {'Origin': 'http://evil.com', 'Cookie': cookies}
        header2 = {'Origin': scheme + domain2, 'Cookie': cookies}
        header3 = {'Origin': scheme + domain3, 'Cookie': cookies}

    Choices(host, scheme, choice)


def Choices(host, port, choice):
    if choice == 2:
        endpoint = input("Enter the Custom Endpoint : ").strip()
        WrongChoice(endpoint, port)
    elif choice == 1:
        print("Checking Default Host ")
        WrongChoice(host, port)
    else:
        print("Wrong Choice")
        print("Checking Default Host")
        WrongChoice(host, port)


def WrongChoice(host, port):
    url = port + host
    for payload, check_val in [(header1, 'evil.com'), (header2, domain2), (header3, domain2)]:
        print("Testing with Payload %s" % payload)
        try:
            response = requests.get(url, headers=payload, timeout=10)
            acao = response.headers.get('Access-Control-Allow-Origin', '')
            if check_val in acao or check_val in str(response.headers):
                print("Vulnerable to Cross Origin Resource Sharing")
            else:
                print("Not Vulnerable to Cross Origin Resource Sharing")
        except Exception as e:
            print("Error: %s" % e)
        print('')
