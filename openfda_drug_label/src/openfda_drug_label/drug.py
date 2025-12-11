from dotenv import load_dotenv
import os
import requests
import pandas as pd

from api import Drug
class Drug:
    def __init__(self, raw_json):
        if isinstance(raw_json["results"][0], dict):
            self.raw = raw_json["results"][0]
        else:
            raise TypeError("Expected a openFDA list of dictionary response")
        self.openfda = self.raw.get("openfda", {})
        self.meta = raw_json["meta"]

    def raw_drug(self):
        return self.raw
        
    def get_name(self):
        for criteria in ["brand_name", "generic_name", "substance_name"]:
            if criteria in self.openfda and self.openfda[criteria]:
                return self.openfda[criteria][0]
        else:
            return "No Name"

    def get_parameter(self, parameter):
        if not isinstance(parameter, str):
            raise TypeError("Please input a string to check for parameters")
        if parameter in ["brand_name", "generic_name", "substance_name", "name"]:
            print("Please use get_name function")
            return
        if parameter in self.raw and self.raw[parameter]:
            return self.raw[parameter][0] if isinstance(self.raw[parameter], list) else self.raw[parameter]
        elif parameter in self.openfda and self.openfda[parameter]:
            return self.openfda[parameter][0] if isinstance(self.openfda[parameter], list) else self.openfda[parameter]
        else:
            return None

    def drug_overview(self):
        drug_info = {}
        drug_info["name"] = self.get_name()
        if "upc" in self.openfda and self.openfda["upc"]:
            drug_info["universal production code"] = self.get_parameter("upc")
        for field in ["manufacturer_name", "product_type", "route","description"]:
            split_field = field.split("_")
            modified_field = " ".join(split_field)
            drug_info[modified_field] = self.get_parameter(field)
        drug_info["risk score"] = self.risk_score()[1]
        return drug_info
    def get_date(self):
        if "last_updated" in self.meta:
                return self.meta["last_updated"]
        return None

    def risk_score(self):
        risk_count = 0
        risk_info = {}
        risk_fields = ["overdosage", "boxed_warning", "contraindications", 
                   "drug_interactions", "controlled_substance", "abuse", "dependence", 
                   "precautions", "user_safety_warnings"]
        for risk in risk_fields:
            if risk in self.openfda and self.openfda[risk]:
                risk_count += 1
                risk_info[risk] = True
            elif risk in self.raw and self.raw[risk]:
                risk_count += 1
                risk_info[risk] = True
        risk_score = float (risk_count/len(risk_fields))
        return [risk_info, risk_score]

    def drug_comprehensive(self):
        all_info = {}
        for field in self.raw:
            if field == "openfda":
                for subfield in self.openfda:
                    all_info[subfield] = self.openfda[subfield]
            else:
                all_info[field] = self.raw[field]
        return all_info