---
title: "Basic HttpWebRequest/Response"
date: "2009-05-10 22:03:00"
last_modified_at: "2016-05-07 16:50:00-04:00"
categories:
  - "Coder"
tags:
  - ".NET"
  - "ASP.NET"
  - "HttpWebRequest"
  - "Tips and Tricks"
---

A friend recently asked how do you make a call to a web page via code. For example, the web page might be designed to return some data in a text-based format and filtered by query string parameters. (While this is more commonly done using a web service, it can also be accomplished by controlling the output of the HttpResponse object.) The following is a basic demonstration of how you might go about coding this in Visual C#:

```csharp

///
<summary>
/// Makes a request to a Uniform Resource Identifier (URI) for accessing data from the Internet.
/// </summary>
///The URI that identifies the Internet resource.
///The URI of the proxy server.
/// Returns a response to an Internet request.
/// Returns a message that describes the current exception.
///
///     GetWebResponse("http://twitter.com/DeveloperInfra", null);
///
private static System.String GetWebResponse(System.String requestUriString, System.String proxyAddress)
{
    System.Net.WebResponse webResponse = null;
    System.IO.StreamReader stream = null;
    System.String result = null;

    try
    {
        /* Initialize the web request. */
        System.Net.HttpWebRequest webRequest = (System.Net.HttpWebRequest)System.Net.HttpWebRequest.Create(requestUriString);
        /* Optionally specify the User Agent. */
        webRequest.UserAgent = "Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1; .NET CLR 1.1.4322; .NET CLR 2.0.50727)";
        /* Optionally create a proxy for the request object to use if you sit behind a firewall. */
        if (System.String.IsNullOrEmpty(proxyAddress) == false)
        {
            System.Net.WebProxy webProxy = new System.Net.WebProxy(proxyAddress);
            webRequest.Proxy = webProxy;
        }

        /* Make a synchronous request and convert the response into something we can consume. */
        webResponse = webRequest.GetResponse();
        stream = new System.IO.StreamReader(webResponse.GetResponseStream());
        result = stream.ReadToEnd();
    }
    catch (Exception ex)
    {
        //TODO: Log and handle the exception rather than just pass it back.
        result = System.String.Format("Error: {0}", ex.ToString());
    }
    finally
    {
        /* Clean-up system resources. */
        if (stream != null) { stream.Close(); }
        if (webResponse != null) { webResponse.Close(); }
    }

    return result;
}
```

The first step is to initialize the web request by calling the [Create](http://msdn.microsoft.com/en-us/library/bw00b1dc.aspx "System.Net.HttpWebRequest Create Method (String)") method in the [System.Net.HttpWebRequest](http://msdn.microsoft.com/en-us/library/system.net.httpwebrequest.aspx "System.Net.HttpWebRequest Class") class. It is preferred to use this method rather than the HttpWebRequest constructor. The method takes one parameter which is the URI for the web page you want to call including any query string parameters. For example, you could use the URI for my Twitter profile: “[http://twitter.com/DeveloperInfra](http://twitter.com/DeveloperInfra "http://twitter.com/DeveloperInfra")”. In the example above, the object that is returned from the method is cast as a System.Net.HttpWebRequest rather than the default generic System.Net.WebRequest object since I can control scheme of the URI. You can also optionally specify the User Agent and/or Proxy based upon your particular requirements.

Now that the web request has been initialized, you can actually make a synchronous request to the web page by calling the [GetResponse](http://msdn.microsoft.com/en-us/library/system.net.httpwebrequest.getresponse.aspx "System.Net.HttpWebRequest GetResponse Method") method. Up until now, you have not actually called any web page or resource. The method returns a [WebResponse](http://msdn.microsoft.com/en-us/library/system.net.webresponse.aspx "System.Net.WebResponse Object") object that contains the actual response from the web page request. Once you have that, you can quickly stream the data returned out of the object and convert it into a string that can easily be consumed elsewhere. In the case where I have used this code before, we took the XML string that was returned from calling a third-party web page and loaded it into an XmlDocument that was then used to update a SQL Server database table.

![Works on My Machine Certification Program](/assets/images/2009/05/works-on-my-machine-starburst_thumb.png "works-on-my-machine-starburst_thumb"){: .align-right}As this is my first code example, I must point out the “Works on My Machine Disclaimer”. All postings on this blog are provided “AS IS” with no warranties, confer no rights, and offer exactly zero support. If it deletes files or kills your family cat, you have been warned. It might work great, and it might not. It hasn’t been tested against the myriad of other products out there, but it *works on my machine*. Good luck!
