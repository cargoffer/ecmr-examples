using System;
using System.Net.Http;
using System.Text;
using System.Text.Json;
using Microsoft.Xrm.Sdk;

namespace Cargoffer.Plugins
{
    public class CreateEcmr : IPlugin
    {
        private const string ApiUrl = "https://ecmr.api.cargoffer.com";
        
        public void Execute(IServiceProvider serviceProvider)
        {
            var context = serviceProvider.GetService(typeof(IPluginExecutionContext)) 
                as IPluginExecutionContext;
            var delivery = context.InputParameters["Target"] as Entity;
            
            var payload = new {
                sender = new {
                    company_name = delivery.GetAttributeValue<string>("new_sender"),
                    cif = delivery.GetAttributeValue<string>("new_sender_cif")
                },
                receiver = new {
                    company_name = delivery.GetAttributeValue<string>("new_receiver"),
                    cif = delivery.GetAttributeValue<string>("new_receiver_cif")
                },
                goods = new {
                    description = delivery.GetAttributeValue<string>("description"),
                    packages = delivery.GetAttributeValue<int>("new_packages"),
                    weight = delivery.GetAttributeValue<decimal>("new_weight")
                }
            };
            
            var client = new HttpClient();
            var response = client.PostAsync(
                $"{ApiUrl}/ecmr",
                new StringContent(JsonSerializer.Serialize(payload), 
                Encoding.UTF8, 
                "application/json"
            ).Result;
        }
    }
}
