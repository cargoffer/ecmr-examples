# JavaScript/Node.js SDK

JavaScript client for Cargoffer ECMR API.

## Installation

```bash
npm install @cargoffer/ecmr-client
```

## Usage

```javascript
const { ECMRClient } = require('@cargoffer/ecmr-client');
const client = new ECMRClient('YOUR_API_KEY');
const result = await client.createEcmr(...);
console.log(result.service_code);
```
