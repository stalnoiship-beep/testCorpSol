using System.Text.Json;
using System.Text.Json.Serialization;
using System.Threading.Tasks;
using Avalonia.Logging;
using CommunityToolkit.Mvvm.ComponentModel;
using FrontAppl.Views;

namespace FrontAppl.ViewModels;

public partial class MainWindowViewModel : ViewModelBase
{
    
    [ObservableProperty]
    private  string _employee = string.Empty;
    [ObservableProperty]
    private  string _user = string.Empty;
  
      [ObservableProperty]
    private  string _password  = string.Empty;

      [ObservableProperty]
    private  string _myLogger = string.Empty;

    public async void LoginCommand()
    {
        //var config = JsonConfigurationF.LoadConfig();
        //string burl = config.ApiBaseUrl;

    HttpServer server = new HttpServer();

    string json = JsonSerializer.Serialize(new Person{employee = Employee, username = User, password = Password});
    MyLogger = await server.POSTString(json);
        //CreateAccountWind account = new CreateAccountWind();
        //account.Show();
    }




}

public class Person
{
    public   string employee { get; set; } = string.Empty;
   
    public   string username { get; set; } = string.Empty;
  
    public   string password { get; set; } = string.Empty;

}
