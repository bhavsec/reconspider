import requests
from plugins.api import phoneapis


def Phonenumber(ph):
    print('[+] Fetching Phonenumber Details...\n')
    apikey = phoneapis()
    if apikey == "":
        print("Add NumVerify api key to plugins/api.py")
        return
    ph = ''.join([i for i in ph if i.isdigit()])
    last_error = "Unable to validate phone number"
    for api_key in apikey.split(","):
        url = "http://apilayer.net/api/validate?access_key=" + api_key + "&number=" + str(ph)
        try:
            response = requests.get(url, timeout=15)
            data = response.json()
            if 'error' in data:
                last_error = str(data['error'].get('info', last_error)).split(".")[0]
                continue
            elif data.get('valid') is False:
                print("Error: Invalid Mobile Number")
                return
            else:
                print("Number: " + str(data.get('number', '')))
                print("Type: " + str(data.get('line_type', '')))
                print("CountryCode: " + str(data.get('country_code', '')))
                print("Country: " + str(data.get('country_name', '')))
                print("Location: " + str(data.get('location', '')))
                print("Carrier: " + str(data.get('carrier', '')))
                print("")
                return
        except Exception as e:
            last_error = str(e)
            continue
    print(last_error)
