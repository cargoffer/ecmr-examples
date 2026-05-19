# Odoo Integration Examples

This folder contains examples for integrating Cargoffer ECMR API with Odoo.

## Prerequisites

- Odoo 14+ (Python 3.8+)
- `xmlrpc2` library for Odoo 16+

## Installation

```bash
pip install xmlrpc2 requests flask
```

## Files

| File | Description |
|------|-------------|
| `create_ecmr.py` | Create eCMR from Odoo sale order |
| `webhook_handler.py` | Handle webhooks from Cargoffer |
| `sync_drivers.py` | Sync drivers with Odoo contacts |

## Usage

### 1. Create eCMR from Sale Order

```python
from create_ecmr import OdooECMRClient

ecmr = OdooECMRClient("YOUR_API_KEY")
order = {
    "partner_id": [1, "ACME LOGISTICS SL"],
    "partner_shipping_id": [2, "Client Location"],
    "weight": 500
}
result = ecmr.create_from_order(order)
print(f"eCMR: {result['service_code']}")
```

### 2. Webhook Handler

```python
# Run webhook server
python webhook_handler.py

# Configure webhook URL in Cargoffer dashboard:
# https://your-server.com/webhook/ecmr
```

### 3. Sync Drivers

```python
from sync_drivers import DriverSyncer

syncer = DriverSyncer(
    odoo_url="http://odoo:8069/xmlrpc/",
    odoo_db="prod",
    odoo_user="admin",
    odoo_pass="password",
    ecmr_api_key="YOUR_API_KEY"
)
result = syncer.sync_all()
```