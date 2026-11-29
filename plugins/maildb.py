import requests


def maildb(domain_or_email):
    target = domain_or_email.strip()
    if "@" in target:
        target = target.split("@", 1)[1]
    if "://" in target:
        target = target.split("://", 1)[1]
    target = target.split("/", 1)[0]

    if "." not in target:
        print("Error: Invalid Domain")
        return

    try:
        req = requests.get(
            "https://api.hunter.io/v2/domain-search?domain="
            + target
            + "&api_key=9f189e87e011a1d2f3013ace7b14045dec60f62c",
            timeout=15,
        )
        j = req.json()
    except Exception as e:
        print("Error contacting Hunter.io: %s" % e)
        return

    if "errors" in j or "data" not in j:
        errs = j.get("errors", [])
        detail = errs[0].get("details", "API error") if errs else "Unavailable"
        print("Error: %s" % detail)
        return

    emails = j["data"].get("emails", [])
    print("[+] Breaching from " + target + "...\n")
    if not emails:
        print("No emails found for " + target)
        return
    for item in emails:
        print("Email ID   :", item.get("value"))
        print("First Name :", item.get("first_name"))
        print("Last Name  :", item.get("last_name"))
        if item.get("position") is not None:
            print("Position   :", item.get("position"))
        if item.get("linkedin") is not None:
            print("Linkedin   :", item.get("linkedin"))
        if item.get("twitter") is not None:
            print("Twitter    :", item.get("twitter"))
        print()
