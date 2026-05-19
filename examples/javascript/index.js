const BASE_URL = 'https://ecmr.api.cargoffer.com';

class ECMRClient {
  constructor(apiKey, baseUrl = BASE_URL) {
    this.apiKey = apiKey;
    this.baseUrl = baseUrl;
  }
  
  _headers() {
    return {
      'Authorization': `Apikey ${this.apiKey}`,
      'Content-Type': 'application/json'
    };
  }
  
  // ECMR Operations
  async createEcmr(payload) {
    const res = await fetch(`${this.baseUrl}/ecmr`, {
      method: 'POST',
      headers: this._headers(),
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    return data.data;
  }
  
  async getEcmr(serviceCode) {
    const res = await fetch(`${this.baseUrl}/ecmr/${serviceCode}`, {
      headers: this._headers()
    });
    const data = await res.json();
    return data.data;
  }
  
  async updateEcmr(serviceCode, payload) {
    const res = await fetch(`${this.baseUrl}/ecmr/${serviceCode}`, {
      method: 'PUT',
      headers: this._headers(),
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    return data.data;
  }
  
  async deleteEcmr(serviceCode) {
    const res = await fetch(`${this.baseUrl}/ecmr/${serviceCode}`, {
      method: 'DELETE',
      headers: this._headers()
    });
    return res.status === 200;
  }
  
  async lockEcmr(serviceCode) {
    const res = await fetch(`${this.baseUrl}/ecmr/lock/${serviceCode}`, {
      method: 'PUT',
      headers: this._headers()
    });
    const data = await res.json();
    return data.data;
  }
  
  // Signatures
  async signSender(serviceCode, signature) {
    const res = await fetch(`${this.baseUrl}/ecmr/sign/sender/${serviceCode}`, {
      method: 'PUT',
      headers: this._headers(),
      body: JSON.stringify({ signature, signed_at: new Date().toISOString() })
    });
    return res.json();
  }
  
  async signPickup(serviceCode, signature) {
    const res = await fetch(`${this.baseUrl}/ecmr/sign/pickup/${serviceCode}`, {
      method: 'PUT',
      headers: this._headers(),
      body: JSON.stringify({ signature, signed_at: new Date().toISOString() })
    });
    return res.json();
  }
  
  async signDelivery(serviceCode, signature) {
    const res = await fetch(`${this.baseUrl}/ecmr/sign/delivery/${serviceCode}`, {
      method: 'PUT',
      headers: this._headers(),
      body: JSON.stringify({ signature, signed_at: new Date().toISOString() })
    });
    return res.json();
  }
  
  // QR
  async getQR(serviceCode) {
    const res = await fetch(`${this.baseUrl}/ecmr/qr/${serviceCode}`, {
      headers: this._headers()
    });
    const data = await res.json();
    return data.data?.qr_url;
  }
  
  async validateQR(serviceCode) {
    const res = await fetch(`${this.baseUrl}/ecmr/qr/check/${serviceCode}`, {
      headers: this._headers()
    });
    return res.json();
  }
  
  // Drivers
  async createDriver(payload) {
    const res = await fetch(`${this.baseUrl}/drivers/`, {
      method: 'POST',
      headers: this._headers(),
      body: JSON.stringify(payload)
    });
    return res.json();
  }
  
  async listDrivers(limit = 50) {
    const res = await fetch(`${this.baseUrl}/drivers/?limit=${limit}`, {
      headers: this._headers()
    });
    const data = await res.json();
    return data.data?.docs;
  }
  
  // Vehicles
  async createVehicle(payload) {
    const res = await fetch(`${this.baseUrl}/vehicles/`, {
      method: 'POST',
      headers: this._headers(),
      body: JSON.stringify(payload)
    });
    return res.json();
  }
  
  async listVehicles(limit = 50) {
    const res = await fetch(`${this.baseUrl}/vehicles/?limit=${limit}`, {
      headers: this._headers()
    });
    const data = await res.json();
    return data.data?.docs;
  }
}

module.exports = { ECMRClient };
