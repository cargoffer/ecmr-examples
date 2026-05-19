"""Sync drivers between Odoo and Cargoffer ECMR"""
import requests
from typing import Dict, Any, List

class DriverSyncError(Exception):
    pass

class DriverSyncer:
    """Sync Odoo contacts as Cargoffer drivers"""
    
    def __init__(
        self,
        odoo_url: str,
        odoo_db: str,
        odoo_user: str,
        odoo_pass: str,
        ecmr_api_key: str,
        base_url: str = "https://ecmr.api.cargoffer.com"
    ):
        self.odoo_url = odoo_url
        self.odoo_db = odoo_db
        self.odoo_user = odoo_user
        self.odoo_pass = odoo_pass
        self.base_url = base_url
        
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Apikey {ecmr_api_key}",
            "Content-Type": "application/json"
        })
    
    def _get_odoo_contacts(self) -> List[Dict[str, Any]]:
        """Get contacts from Odoo (simplified - use xmlrpc2 in production)"""
        # In production, use xmlrpc2 to query Odoo
        return []
    
    def _create_driver(self, contact: Dict[str, Any]) -> str:
        """Create driver in Cargoffer ECMR"""
        payload = {
            "name": contact.get("name", ""),
            "phone": contact.get("phone", ""),
            "email": contact.get("email"),
            "license": contact.get("license", "N/A"),
            "address": {
                "street": contact.get("street", ""),
                "city": contact.get("city", ""),
                "country": "ES"
            }
        }
        
        response = self.session.post(f"{self.base_url}/drivers/", json=payload)
        
        if response.status_code == 200:
            return response.json().get("data", {}).get("_id")
        return None
    
    def sync_all(self, dry_run: bool = False) -> Dict[str, int]:
        """Sync all drivers"""
        contacts = self._get_odoo_contacts()
        
        created, updated, skipped = 0, 0, 0
        
        for contact in contacts:
            if not dry_run:
                driver_id = self._create_driver(contact)
                if driver_id:
                    created += 1
                else:
                    skipped += 1
            else:
                created += 1
        
        return {"created": created, "updated": updated, "skipped": skipped}


if __name__ == "__main__":
    import os
    
    syncer = DriverSyncer(
        odoo_url=os.environ.get("ODOO_URL", ""),
        odoo_db=os.environ.get("ODOO_DB", ""),
        odoo_user=os.environ.get("ODOO_USER", ""),
        odoo_pass=os.environ.get("ODOO_PASS", ""),
        ecmr_api_key=os.environ.get("ECMR_API_KEY", "")
    )
    
    result = syncer.sync_all(dry_run=True)
    print(f"Sync result: {result}")