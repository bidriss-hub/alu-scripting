#!/usr/bin/python3
"""Count keywords in all hot Reddit posts."""

import requests


def count_words(subreddit, word_list):
    """Recursively count and print keyword occurrences."""
    counts = {}
    words = [word.lower() for word in word_list]

    for word in words:
        counts[word] = 0

    def fetch(after=None):
        """Recursively fetch all hot posts."""
        url = "https://www.reddit.com/r/{}/hot.json".format(subreddit)
        headers = {
            "User-Agent": "Mozilla/5.0 (compatible; ALU-API-Advanced/1.0)"
        }
        params = {"limit": 100}

        if after:
            params["after"] = after

        response = requests.get(
            url,
            headers=headers,
            params=params,
            allow_redirects=False
        )

        if response.status_code != 200:
            return

        data = response.json().get("data")

        if not data:
            return

        for post in data.get("children", []):
            title = post.get("data", {}).get("title", "").lower()

            for word in words:
                counts[word] += title.split().count(word)

        next_after = data.get("after")

        if next_after:
            fetch(next_after)

    fetch()

    sorted_words = sorted(
        counts.items(),
        key=lambda item: (-item[1], item[0])
    )

    for word, count in sorted_words:
        if count > 0:
            print("{}: {}".format(word, count))
