"""DeCA Generator - October 2026 mandatory"""
import requests
from typing import Dict, Any
from datetime import datetime, timedelta

class DeCAError(Exception):
    pass

class DeCAGenerator:
    """Generate DeCA for transport operations"""
    
    BASE_URL = "https://ecmr.api.cargoffer.com"
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Apikey {api_key}",
            "Content-Type": "application/json"
        })
    
    def generate_deca(
        self,
        vehicle_plate: str,
        driver_license: str,
        transport_auth: str,
        route_origin: str,
        route_destination: str,
        goods_description: str,
        weight: float,
        packages: int = 1
    ) -> Dict[str, Any]:
        """
        Generate DeCA (automatically created with eCMR)
        
        Args:
            vehicle_plate: Vehicle license plate (e.g., "1234-ABC")
            driver_license: Driver license number
            transport_auth: Transport authorization number
            route_origin: Origin address
            route_destination: Destination address
            goods_description: Description of goods
            weight: Weight in kg
            packages: Number of packages
        """
        payload = {
            "vehicle": {
                "plate": vehicle_plate.upper().replace(" ", "-")
            },
            "driver": {
                "license": driver_license,
                "license_type": "C"
            },
            "transport_authorization": transport_auth,
            "route": {
                "origin": route_origin,
                "destination": route_destination
            },
            "goods": {
                "description": goods_description,
                "weight": weight,
                "packages": packages
            },
            "sender": {"company_name": "Your Company SL"},
            "receiver": {"company_name": "Receiver SL"}
        }
        
        response = self.session.post(f"{self.BASE_URL}/ecmr", json=payload)
        
        if response.status_code != 200:
            raise DeCAError(f"Failed: {response.status_code}")
        
        data = response.json()
        
        return {
            "ecmr": data.get("data", {}),
            "deca": {
                "code": data.get("data", {}).get("deca_code"),
                "qr_url": f"{self.BASE_URL}/ecmr/qr/{data.get('data', {}).get('service_code')}",
                "valid_from": datetime.now().isoformat(),
                "valid_until": (datetime.now() + timedelta(days=1)).isoformat()
            }
        }
    
    def validate_qr(self, service_code: str) -> Dict[str, Any]:
        """Validate DeCA QR code"""
        response = self.session.get(f"{self.BASE_URL}/ecmr/qr/check/{service_code}")
        
        if response.status_code == 200:
            return response.json().get("data", {})
        else:
            raise DeCAError(f"Validation failed")


if __name__ == "__main__":
    API_KEY = "your-api-key"
    
    generator = DeCAGenerator(API_KEY)
    
    result = generator.generate_deca(
        vehicle_plate="1234 ABC",
        driver_license="CD-1234567",
        transport_auth="TA-2024-001234",
        route_origin="Calle Origen 1, Madrid",
        route_destination="Calle Destino 1, Barcelona",
        goods_description="Mercancia general",
        weight=1200,
        packages=2
    )
    
    print(f"eCMR: {result['ecmr']['service_code']}")
    print(f"DeCA: {result['deca']['code']}")