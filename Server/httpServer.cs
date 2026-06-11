using System;
using System.Net.Http;
using System.Text;
using System.Threading.Tasks;

public class HttpServer
{
    HttpClient client;
    public string baseUrl;

    public HttpServer()
    {
        baseUrl = "http://10.13.65.6:8000/seoul/v1/login" ;
        client = new HttpClient();
    }

/// <summary>
/// GET запрос серверу
/// </summary>
/// <returns></returns>
    public async Task<string> GetString()
    {
         string respAnswer = null;
            try
            {                
                respAnswer = await client.GetStringAsync(baseUrl );
                
            }
            catch (Exception ex)
            {
                respAnswer = $"Ошибка: {ex.Message}! "  ;
            }
            return respAnswer;
    }

    /// <summary>
/// POST запрос серверу
/// </summary>
/// <returns></returns>
    public async Task<string> POSTString(string mess)
    {        
            string responseBody = "";

            var resp = new StringContent(mess, Encoding.UTF8, "application/json");
            try
            {
                HttpResponseMessage response = await client.PostAsync(baseUrl, resp);

                responseBody = await response.Content.ReadAsStringAsync();
            }
            catch(Exception ex)
            {
                responseBody = $"Ошибка! " + ex.ToString();
            }
             return responseBody;
    }
}