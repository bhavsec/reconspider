import webbrowser
import requests


def reverseimagesearch(img):
    try:
        surl = 'https://www.google.co.in/searchbyimage/upload'
        with open(img, 'rb') as fh:
            murl = {'encoded_image': (img, fh), 'image_content': ''}
            response = requests.post(surl, files=murl, allow_redirects=False, timeout=20)
        fetchUrl = response.headers.get('Location')
        if not fetchUrl:
            print("Unable to retrieve reverse image search redirect URL (HTTP %s)." % response.status_code)
            return
        openWeb = input("Open Search Result in web broser? (Y/N) : ")
        if openWeb.upper() == 'Y':
            webbrowser.open(fetchUrl)
    except OSError:
        print("\nERROR : File Does not Exist\n")
    except Exception as e:
        print("\nERROR : %s\n" % e)
