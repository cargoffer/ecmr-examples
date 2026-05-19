"""Odoo ECMR Client - Create eCMR from Sale Order"""
import requests
from typing import Dict, Any, Optional

class OdooECMRError(Exception):
    pass

class OdooECMRClient:
    """Client for creating ECMR from Odoo data"""
    
    def __init__(self, api_key: str, base_url: str = "https://ecmr.api.cargoffer.com"):
        self.api_key = api_key
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Apikey {api_key}",
            "Content-Type": "application/json"
        })
    
    def create_from_order(self, order: Dict[str, Any]) -> Dict[str, Any]:
        """Create an ECMR from an Odoo sale order"""
        
        payload = {
            "sender": {
                "company_name": order.get("partner_id", [None, ""])[1] if isinstance(order.get("partner_id"), list) else "",
                "cif": "B12345678"  # TODO: Get from order
            },
            "receiver": {
                "company_name": order.get("partner_shipping_id", [None, ""])[1] if isinstance(order.get("partner_shipping_id"), list) else ""
            },
            "from": {
                "address": "Warehouse",
                "postal_code": "28001",
                "country": "ES"
            },
            "to": {
                "address": "Delivery Address",
                "postal_code": "08001",
                "country": "ES"
            },
            "goods": {
                "description": "Goods",
                "packages": 1,
                "pallets": 1,
                "weight": order.get("weight", 100)
            }
        }
        
        response = self.session.post(f"{self.base_url}/ecmr", json=payload)
        
        if response.status_code == 200:
            return response.json().get("data", {})
        else:
            raise OdooECMRError(f"API error: {response.status_code}")
    
    def create_from_picking(self, picking: Dict[str, Any]) -> Dict[str, Any]:
        """Create ECMR from Odoo stock picking"""
        
        payload = {
            "sender": {"company_name": "Warehouse"},
            "receiver": {"company_name": "Customer"},
            "from": {"address": "Warehouse", "postal_code": "28001", "country": "ES"},
            "to": {"address": "Delivery", "postal_code": "08001", "country": "ES"},
            "goods": {
                "description": "Transport",
                "packages": 1,
                "pallets": 1,
                "weight": picking.get("weight", 0)
            }
        }
        
        response = self.session.post(f"{self.base_url}/ecmr", json=payload)
        
        if response.status_code == 200:
            return response.json().get("data", {})
        else:
            raise OdooECMRError(f"API error: {response.status_code}")


if __name__ == "__main__":
    API_KEY = "YOUR_ECMR_API_KEY"
    client = OdooECMRClient(API_KEY)
    
    # Example order
    order = {
        "partner_id": [1, "ACME LOGISTICS SL"],
        "partner_shipping_id": [2, "Client Location"],
        "weight": 500
    }
    
    result = client.create_from_order(order)
    print(f"eCMR: {result.get('service_code')}")