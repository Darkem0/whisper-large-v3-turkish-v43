// Put this file in a .NET 8 console project and run dotnet run -- audio.wav.
using System.Net.Http.Headers;
using System.Text.Json;

if (args.Length != 1)
{
    Console.Error.WriteLine("Usage: dotnet run -- audio.wav");
    return 2;
}

var endpoint = (Environment.GetEnvironmentVariable("WHISPER_API_BASE")
    ?? "http://127.0.0.1:8000/v1").TrimEnd('/');
using var client = new HttpClient { Timeout = TimeSpan.FromMinutes(3) };
using var form = new MultipartFormDataContent();
await using var audio = File.OpenRead(args[0]);
using var file = new StreamContent(audio);
file.Headers.ContentType = new MediaTypeHeaderValue("application/octet-stream");
form.Add(file, "file", Path.GetFileName(args[0]));
form.Add(new StringContent("whisper-tr-large-v3-v43"), "model");
form.Add(new StringContent("tr"), "language");
using var response = await client.PostAsync(endpoint + "/audio/transcriptions", form);
response.EnsureSuccessStatusCode();
using var data = JsonDocument.Parse(await response.Content.ReadAsStringAsync());
Console.WriteLine(data.RootElement.GetProperty("text").GetString());
return 0;
