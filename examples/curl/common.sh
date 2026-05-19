#!/bin/bash
# Common cURL examples for ECMR API

export ECMR_API_KEY="${ECMR_API_KEY:-your-api-key}"
export BASE_URL="${BASE_URL:-https://ecmr.api.cargoffer.com}"

# Headers
HEADERS="-H 'Authorization: Apikey $ECMR_API_KEY' -H 'Content-Type: application/json'"

# Create eCMR
create_ecmr() {
  curl -s -X POST "$BASE_URL/ecmr" $HEADERS -d "$1"
}

# Get eCMR
get_ecmr() {
  curl -s "$BASE_URL/ecmr/$1" $HEADERS
}

# Sign sender
sign_sender() {
  curl -s -X PUT "$BASE_URL/ecmr/sign/sender/$1" $HEADERS \
    -d '{"signature":"base64-signature"}'
}

# Sign pickup
sign_pickup() {
  curl -s -X PUT "$BASE_URL/ecmr/sign/pickup/$1" $HEADERS \
    -d '{"signature":"base64-signature"}'
}

# Sign delivery
sign_delivery() {
  curl -s -X PUT "$BASE_URL/ecmr/sign/delivery/$1" $HEADERS \
    -d '{"signature":"base64-signature"}'
}

# Get QR
get_qr() {
  curl -s "$BASE_URL/ecmr/qr/$1" $HEADERS
}

# List drivers
list_drivers() {
  curl -s "$BASE_URL/drivers/" $HEADERS
}

# List vehicles
list_vehicles() {
  curl -s "$BASE_URL/vehicles/" $HEADERS
}
