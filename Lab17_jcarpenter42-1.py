"""
Hacker News Top Articles
Jonathan Carpenter
This script retrieves the information of the top articles on news.ycombinator.com (Hacker News)
12/17/2025
"""

from operator import itemgetter

import requests



# Make an API call and check the response.
def get_article_ids():
    """
    Fetches the list of current top story IDs from the Hacker News Firebase API.

    Returns:
        requests.Response: The raw response object from the API call containing the list of top story IDs in JSON format.
    """

    url = "https://hacker-news.firebaseio.com/v0/topstories.json"
    r = requests.get(url)
    print(f"Status code: {r.status_code}")
    return r




def get_article(submission_id):
    """
    Retrieves the full details of a single Hacker News article by its ID.

    Args:
        submission_id (int): The unique ID of the article/item on Hacker News.

    Returns:
        dict: The JSON response parsed into a Python dictionary containing
              all available fields for the article.
    """

    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    print(f"id: {submission_id}\tstatus: {r.status_code}")
    response_dict = r.json()
    return response_dict
    



def add_sumbission_dict(submission_id, response_dict, submission_dicts):
    """
    Builds a simplified dictionary for a single article and appends it to the list.
    Handles missing 'descendants' (comment count) by defaulting to 0.
    Skips articles entirely if they are missing a 'title'.

    Args:
        submission_id (int): ID of the article.
        response_dict (dict): Full JSON response for the article from the API.
        submission_dicts (list): List to which the processed article dict will be appended.

    Returns:
        None: Modifies submission_dicts in place by appending a dict (or doing nothing
              if the article lacks a title).
    """

    try:
        submission_dict = {
            'title': response_dict['title'],
            'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
            'comments': response_dict['descendants'],
        }
    except KeyError as e:
        # Check if the key error was for descendants or title
        if e.args[0] == 'descendants':
            print(f"Response missing key: {e}")
            submission_dict = {
            'title': response_dict['title'],
            'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
            'comments': 0
            }
        else:
            # If article does not have title, it is not included in submissions dictronary and this function returns
            return

    submission_dicts.append(submission_dict)




def print_sorted_dict(submission_dicts):
    """
    Sorts the list of article dictionaries by comment count (descending) and prints
    formatted information for each article.

    Args:
        submission_dicts (list): List of dictionaries, each containing 'title',
                                 'hn_link', and 'comments' for an article.

    Returns:
        None: Prints formatted output directly to console.
    """
    
    # Sort by number of comments with the highest being first
    submission_dicts = sorted(submission_dicts, key=itemgetter('comments'),reverse=True)

    # print the details of each article
    for submission_dict in submission_dicts:
        print(f"\nTitle: {submission_dict['title']}")
        print(f"Discussion link: {submission_dict['hn_link']}")
        print(f"Comments: {submission_dict['comments']}")

def main():
    """
    Orchestrates the full process:
    - Retrieves top story IDs
    - Fetches details for the top 30 articles
    - Builds simplified dictionaries (handling missing data)
    - Prints the articles sorted by comment count

    Returns:
        None: Executes the complete Hacker News top articles summary.
    """
    r = get_article_ids()

    # Process information about each submission.
    submission_ids = r.json()
    submission_dicts = []

    for submission_id in submission_ids[:30]:
        # Make a new API call for each submission.
        response_dict = get_article(submission_id)

        # Build a dictionary for each article.
        add_sumbission_dict(submission_id, response_dict, submission_dicts)

    print_sorted_dict(submission_dicts)



if __name__ == "__main__":
    main()