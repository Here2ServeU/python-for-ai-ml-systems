"""Send two orders to the counter: a good one, then a bad one. The app must be running."""
import json
import urllib.error
import urllib.request

URL = "http://127.0.0.1:8000/predict"


def ask(pet):
    order = urllib.request.Request(URL, json.dumps(pet).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(order) as reply:
            print(reply.status, json.load(reply))
    except urllib.error.HTTPError as refused:
        problem = json.load(refused)["detail"][0]
        print(refused.code, problem["loc"][-1] + ":", problem["msg"])
    except urllib.error.URLError:
        raise SystemExit("error: the counter is closed. Start the app in another terminal first.")


print("Good order: a kitten")
ask({"age_years": 0, "kind": "cat", "size": "small", "house_trained": "yes"})

print("Bad order: an age below zero")
ask({"age_years": -3, "kind": "cat", "size": "small", "house_trained": "yes"})
