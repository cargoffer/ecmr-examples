# Python SDK

Python client for Cargoffer ECMR API.

## Installation

```bash
pip install ecmr-client
```

## Usage

```python
from ecmr_client import ECMRClient

client = ECMRClient("YOUR_API_KEY")
result = client.create_ecmr(...)
print(result.service_code)
```
