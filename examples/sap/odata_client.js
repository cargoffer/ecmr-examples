// SAP OData Client for ECMR
class ZCargofferOData {
  constructor(baseUrl, apiKey) {
    this.baseUrl = baseUrl;
    this.apiKey = apiKey;
  }
  
  async createECMR(deliveryData) {
    const response = await fetch(`${this.baseUrl}/ecmr`, {
      method: 'POST',
      headers: {
        'Authorization': `Apikey ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(deliveryData)
    });
    return response.json();
  }
  
  async getStatus(serviceCode) {
    const response = await fetch(
      `${this.baseUrl}/ecmr/${serviceCode}`,
      { headers: { 'Authorization': `Apikey ${this.apiKey}` } }
    );
    return response.json();
  }
}
module.exports = { ZCargofferOData };
