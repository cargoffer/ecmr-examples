# cURL Examples

Shell/cURL examples for ECMR API.

## Usage

```bash
# Set API key
export ECMR_API_KEY="your-key"

# Create eCMR
curl -X POST https://ecmr.api.cargoffer.com/ecmr \
  -H "Authorization: Apikey $ECMR_API_KEY" \
  -H "Content-Type: application/json" \
  -d @payload.json
```
