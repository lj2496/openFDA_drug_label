from dotenv import load_dotenv # used to load in api keys for users from hidden .env file
import os # for accessing api key
import requests # for accessing json from openFDA drug/label API

class Drug_Label_Client:
    """
    OVERVIEW:
        The Label Client is an API client class that allows an individual to 
        engage directly with the openFDA Drug/Label API after loading in 
        their API key. Users can use generic_search and search_request in 
        tandem to expedite search-term specific API calls, or use  
        manual_request for non-Drug/label search-specific queries of the 
        broader openFDA API environment.

    ATTRIBUTES
        api_key (str): OpenFDA API key loaded in by user
        base_url (str): Base URL for OpenFDA endpoint (shortcut functions)
        session (requests.Session()): Universal HTTP sesh for API requests

    USAGE EXAMPLE:
        >>> # User function loads in API key as api_key
        >>> client = Drug_Label_Client(api_key)
        >>> advil_items = generic_search("brand_name", "Advil")
        >>> advil_json = search_request(advil_items, limit=1)
        >>> print(advil_json) # prints raw complete json for shortcut query
    """
    def __init__(self, api_key: str):
        """
        OVERVIEW:
            Initializes the Drug_Label_Client by starting a universal API 
            session, stores the user api_key, builds openFDA url base. 
            
        PARAMETERS:
            api_key (str): takes in string (required format) of user key
            
        RETURN VALUE:
            None

        USAGE EXAMPLE:
            >>> # User function loads in API key as api_key
            >>> client = Drug_Label_Client(api_key) # executes __init__
        """
        # start with type error test to ensure string value for api_key
        if not isinstance(api_key, str): 
            raise TypeError(f"The API key must be a string, got {type(api_key).__name__}")

        # After passing, store api_key, base_url, and initialize the requests Session
        self.api_key = api_key
        self.base_url = f"https://api.fda.gov/drug/label.json"
        self.session = requests.Session()
        
    def search_request(self, search_items,limit=5):
        """
        OVERVIEW:

        PARAMETERS:

        RETURN VALUE:

        USAGE EXAMPLE:
        """
        combined_search = "+AND+".join(search_items)
        url = f"{self.base_url}?api_key={self.api_key}&search={combined_search}&sort=effective_time:desc&limit={limit}"
        try:
            response = self.session.get(url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            print(f"API Error: {e}")
            raise
        
    def generic_search (self, parameter, name, exact=False):
        if exact==False:
            search_item = f"openfda.{parameter}:\"{name}\""
            return search_item
        if exact==True:
            search_item = f"openfda.{parameter}.exact:\"{name}\""
            return search_item
    def manual_request(self, url):
        try:
            response = self.session.get(url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            print(f"API Error: {e}")
            raise