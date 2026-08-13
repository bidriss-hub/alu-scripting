#!/usr/bin/python3
"""Query Reddit and print the first 10 hot post titles."""

import requests


def top_ten(subreddit):
    """Print the titles of the first 10 hot posts."""
    url = "https://www.reddit.com/r/{}/hot.json?limit=10".format(subreddit)
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; ALU-API-Advanced/1.0)"
    }

    response = requests.get(
        url,
        headers=headers,
        allow_redirects=False
    )

    if response.status_code != 200:
        print(None)
        return

    data = response.json().get("data")

    if not data:
        print(None)
        return

    posts = data.get("children", [])

    for post in posts[:10]:
        print(post.get("data", {}).get("title"))
