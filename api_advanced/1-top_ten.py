#!/usr/bin/python3
"""Prints the titles of the first 10 hot posts of a subreddit."""
import requests


def top_ten(subreddit):
    """Prints the first 10 hot post titles, or None if the subreddit is invalid."""
    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    headers = {"User-Agent": "alu-scripting:top_ten:v1.0 (by /u/student)"}
    try:
        response = requests.get(url, headers=headers, params={"limit": 10},
                                allow_redirects=False, timeout=10)
        if response.status_code != 200:
            print(None)
            return
        for post in response.json().get("data", {}).get("children", []):
            print(post.get("data", {}).get("title"))
    except (requests.RequestException, ValueError):
        print(None)
