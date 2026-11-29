import requests
from bs4 import BeautifulSoup
import tweepy


def user(choice, username):
    if choice == '1':
        pass
    elif choice == '2':
        ScrapTweets(username)
        return
    elif choice == '3':
        Instagram(username)
        return
    else:
        print("Error: Invalid choice")
        return

    search_string = "https://en-gb.facebook.com/" + username
    try:
        response = requests.get(search_string, timeout=15)
    except Exception as e:
        print("Error: %s" % e)
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    main_div = soup.find(id="globalContainer")

    def find_name():
        if main_div is None:
            print("Name: Unavailable (profile requires login)")
            return
        cover = main_div.find(id="fb-timeline-cover-name")
        if cover is not None:
            print("\nName:" + cover.get_text())
        else:
            print("\nName: Unavailable")

    def find_eduwork_details():
        try:
            education = soup.find(id="pagelet_eduwork")
            if education is None:
                print("No work details found")
                return
            apple = education.find(attrs={"class": "_4qm1"})
            if apple and apple.get_text() != " ":
                for category in education.find_all(attrs={"class": "_4qm1"}):
                    span = category.find('span')
                    if span:
                        print(span.get_text() + " : ")
                    for company in category.find_all(attrs={"class": "_2tdc"}):
                        if company.get_text() != " ":
                            print(company.get_text())
            else:
                print("No work details found")
        except Exception as e:
            print(str(e))
        print()

    def find_home_details():
        home = soup.find(id="pagelet_hometown")
        if home is not None:
            for category in home.find_all(attrs={"class": "_4qm1"}):
                span = category.find('span')
                if span:
                    print(span.get_text() + " : ")
                for company in category.find_all(attrs={"class": "_42ef"}):
                    if company.get_text() != " ":
                        print(company.get_text())
        else:
            print("No Home details found")

    if response.status_code == 200:
        find_name()
        find_eduwork_details()
        find_home_details()
    elif response.status_code == 404:
        print("Error: Profile not found")
    else:
        print("Error: HTTP %s" % response.status_code)


def Instagram(username):
    try:
        r = requests.get("https://www.instagram.com/" + username + "/?__a=1", timeout=15)
        if r.status_code == 200:
            data = r.json()
            res = data['graphql']['user']
            print("\nUsername: " + res['username'])
            print("Full Name: " + res['full_name'])
            try:
                print("Business Category: " + res['edge_follow']['business_category_name'])
            except Exception as e:
                print("Account : Private " + str(e))
            finally:
                print("Biograph: " + res['biography'])
                print("URL: " + str(res['external_url']))
                print("Followers: " + str(res['edge_followed_by']['count']))
                print("Following: " + str(res['edge_follow']['count']))
                print("Profile Picture HD: " + res['profile_pic_url_hd'])
        elif r.status_code == 404:
            print("Error: Profile Not Found")
        else:
            print("Error: HTTP %s" % r.status_code)
    except Exception:
        print("Error: Unable to fetch Instagram profile (endpoint requires authentication)")


def ScrapTweets(username):
    try:
        auth_cls = getattr(tweepy, "OAuth1UserHandler", tweepy.OAuthHandler)
        auth = auth_cls(
            "f0rCnr7Tln5EnIqiD6JcuMIJ8",
            "DmwOASEbukzltfyZx66KQGbguORJkEqpZdGMNvbiefJoIeYvWl",
        )
        auth.set_access_token(
            "884691164900737025-nTLY2Z4KVMX4IS294Ap43hPxmDZrXSW",
            "oDo8dV8RgPaJpa6ifYFgp5F0K7huAb1rIhhUSl2p2ewxA",
        )
        api = tweepy.API(auth)
        user_obj = api.get_user(screen_name=username)

        print("Full Name of the User is : " + str(user_obj.screen_name))
        print()
        print("The ID of the user is : " + str(user_obj.id_str))
        print()

        get_friends = getattr(api, "get_friends", getattr(api, "friends", None))
        if get_friends:
            for friend in get_friends(screen_name=username):
                print(friend.screen_name)

        get_blocked = getattr(api, "get_blocked_ids", getattr(api, "blocks_ids", None))
        if get_blocked:
            description = get_blocked()
            print("This User is blocked by : " + str(description))
    except Exception as e:
        print("Twitter API Error: %s" % e)
