from dotenv import load_dotenv
import os
import requests
import pandas as pd
from .drug import Drug
from .shelf import Shelf
from api import Drug_Label_Client

def make_drugs(api_key, field_list, criteria_list, exact=False, limit=1):
    client = DrugLabelClient(api_key)
    search_items = []
    
    # Build search items
    for i in range(len(field_list)):
        search_items.append(client.generic_search(field_list[i], criteria_list[i], exact=exact))
    
    # Execute search
    result = client.search_request(search_items, limit=limit)  # Use the limit parameter
    
    # Create Drug objects
    drugs = []
    if "results" in result and result["results"]:
        for drug_data in result["results"]:
            # Pass the full result dict with meta included
            drug_dict = {
                "results": [drug_data],
                "meta": result.get("meta", {})
            }
            drugs.append(Drug(drug_dict))
    return drugs

def make_shelf(drugs=[], capacity=None):
    shelf = Shelf(capacity = None)
    shelf.add_drugs(drugs)