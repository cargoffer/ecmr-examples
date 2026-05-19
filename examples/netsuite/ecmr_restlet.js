// NetSuite RESTlet for ECMR
function getRequest() {
  var request = JSON.parse(context.request.body || '{}');
  var action = request.action;
  
  var response = { success: false, data: null, error: null };
  
  try {
    if (action === 'create') {
      response.data = createECMR(request.data);
      response.success = true;
    } else if (action === 'get') {
      response.data = getECMR(request.service_code);
      response.success = true;
    }
  } catch (e) {
    response.error = e.message;
  }
  
  return response;
}

function createECMR(data) {
  var apiKey = runtime.getCurrentUser().getPreference('CUSTOMHEADER_ECMR_APIKEY');
  
  var headers = {
    'Authorization': 'Apikey ' + apiKey,
    'Content-Type': 'application/json'
  };
  
  var url = 'https://ecmr.api.cargoffer.com/ecmr';
  var response = https.post({
    url: url,
    body: JSON.stringify(data),
    headers: headers
  });
  
  return JSON.parse(response.body).data;
}
