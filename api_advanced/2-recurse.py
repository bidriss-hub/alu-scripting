#!/usr/bin/python3
"""Recursively retrieve all hot Reddit posts."""

import requests


def recurse(subreddit, hot_list=[]):
    """Recursively return titles of all hot posts."""
    url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; ALU-API-Advanced/1.0)"
    }

    response = requests.get(
        url,
        headers=headers,
        params={"limit": 100},
        allow_redirects=False
    )

    if response.status_code != 200:
        return None

    data = response.json().get("data")

    if not data:
        return None

    for post in data.get("children", []):
        title = post.get("data", {}).get("title")
        if title:
            hot_list.append(title)

    after = data.get("after")

    if after is None:
        return hot_list

    next_url = "{}&after={}".format(url, after)

    response = requests.get(
        next_url,
        headers=headers,
        allow_redirects=False
    )

    if response.status_code != 200:
        return hot_list

    next_data = response.json().get("data")

    if not next_data:
        return hot_list

    for post in next_data.get("children", []):
        title = post.get("data", {}).get("title")
        if title:
            hot_list.append(title)

    if next_data.get("after") is None:
        return hot_list

    return recurse(subreddit, hot_list)
