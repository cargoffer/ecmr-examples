* Send ECMR to Cargoffer from SAP
REPORT z_cargoffer_send_ecmr.

DATA: lv_url       TYPE string,
      lv_json     TYPE string,
      ls_ecmr     TYPE z_ecmr_create,
      ls_response TYPE z_ecmr_response.

CONSTANTS: lc_base_url TYPE string VALUE 'https://ecmr.api.cargoffer.com'.

SELECT SINGLE
  likp~vbeln AS delivery,
  likp~kundn AS customer
FROM likp
JOIN lips ON likp~vbeln = lips~vbeln
WHERE likp~vbeln = @gs_data-delivery
INTO CORRESPONDING FIELDS OF ls_ecmr.

* Call Cargoffer API (use ABAP HTTP client)
PERFORM call_ecmr_api USING ls_ecmr CHANGING ls_response.

* Store service code
UPDATE likp SET xabc_service_code = ls_response-service_code
WHERE vbeln = gs_data-delivery.
