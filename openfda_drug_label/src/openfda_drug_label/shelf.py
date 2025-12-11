from dotenv import load_dotenv
import os
import requests
import pandas as pd
from .drug import Drug

class Shelf:
    def __init__(self, capacity = None,):
        self.corelist = []
        self.capacity = capacity
    def add_drug (self, drug):
        if not isinstance(drug, Drug):
            raise TypeError("Please input a Drug to check for parameters")
        for item in self.corelist:
            if drug.get_name() == item.get_name():
                raise TypeError("Redundant - Drug already in the list")
        if self.capacity:
            if len(self.corelist) >= self.capacity:  # Changed > to >=
                raise TypeError("Shelf is full")
        self.corelist.append(drug)
        
    def remove_drug (self, name):
        if not isinstance(name, str):
            raise TypeError("Please input a string with the name of a drug to check for drugs to remove")
        for item in self.corelist:
            if name == item.get_name():
                self.corelist.remove(item)
        return
    def add_drugs (self, drug_list):
        if not isinstance(drug_list, list):
            raise TypeError("Please input a list of drugs")
        for drug in drug_list:
            if not isinstance(drug, Drug):
                raise TypeError("Please input a list of drugs into the function")
        for drug in drug_list:
            self.add_drug(drug)
    
    def shelf_stats(self):
        if not self.corelist:
            return {
                "oldest_drug": None,
                "newest_drug": None,
                "average_risk_score": None,
                "average_total_fields": None,
                "percentage_full": 0
            }
        oldest_drug = None
        newest_drug = None
        oldest_date = None
        newest_date = None
        total_risk_score = 0
        total_fields_count = 0
        
        for drug in self.corelist:
            drug_date = drug.get_date()
            if oldest_date is None or drug_date < oldest_date:
                oldest_date = drug_date
                oldest_drug = [drug.get_name(), oldest_date]
            if newest_date is None or drug_date > newest_date:
                newest_date = drug_date
                newest_drug = [drug.get_name(), newest_date]
            total_risk_score += drug.risk_score()[1]
            comprehensive_data = drug.drug_comprehensive()
            total_fields_count += len(comprehensive_data)
        num_drugs = len(self.corelist)
        average_risk_score = total_risk_score / num_drugs
        average_total_fields = total_fields_count / num_drugs
        percentage_full = None
        if self.capacity:
            percentage_full = len(self.corelist)/self.capacity
        return {
            "oldest_drug": oldest_drug,
            "newest_drug": newest_drug,
            "average_risk_score": average_risk_score,
            "average_total_fields": average_total_fields,
            "percentage_full": percentage_full
        }
                