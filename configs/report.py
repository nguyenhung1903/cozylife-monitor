import os
from utils.general import dict_to_namespace

reportParams = {
    "SECONDS_PER_HOUR": 3_600,
    "WATTS_PER_KILOWATT": 1_000,
    "WATT_SECONDS_PER_KWH": 3_600_000,
    
    "PRICE_PER_KILOWATT": 3_500,
    "PRICE_TYPE": "VND"
}

reportParams = dict_to_namespace(reportParams)
