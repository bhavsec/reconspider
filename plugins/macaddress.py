import requests


def MacAddressLookup(mac):
    try:
        resp = requests.get("https://api.macvendors.com/" + mac, timeout=10)
        if resp.status_code == 200 and resp.text.strip():
            print("Company: " + resp.text.strip())
            print("")
            return
    except Exception:
        pass

    try:
        response = requests.get("https://macvendors.co/api/" + mac, timeout=10)
        result = response.json()
        final = result.get("result")
        if isinstance(final, dict) and "error" not in final:
            print("Company:" + str(final.get("company", "")))
            print("Address:" + str(final.get("address", "")))
            print("Country:" + str(final.get("country", "")))
            print("")
            return
    except Exception:
        pass

    print("Error: MAC vendor not found")
