---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiAI"
title: "FortiAI data privacy"
pages: [987, 991]
---

# FortiAI data privacy

<!-- page 987 -->

FortiManager and FortiAI protects your data by masking private information such as IP addresses before it is sent to the FortiAI large language model (LLM) for processing. In this topic you can find a list of protected data as well as the process FortiManager follows to protect your data.

## Protected data

The following list of data is considered private and will be masked on FortiManager before it is sent to the FortiAI LLM. See How private data is protected on page 988.

- IoT devices' MAC addresses, vendors, and hostnames

- The FortiGate device name on FortiManager

- The "root" keyword

- VDOM names

- IPv4 and IPv6 addresses

- MAC addresses

Private data included in images such as topologies that are uploaded to FortiAI will not be masked when the image is sent to the LLM for processing. When uploading an image to FortiAI, FortiManager will present a warning message that the administrator can use to confirm or cancel the upload before it is sent to the LLM for processing.

<!-- page 988 -->

## How private data is protected

**1.** The FortiAI assistant identifies information in a query that matches the list of protected data. **2.** FortiManager masks the private data, and the masked data is returned to the FortiAI assistant. **3.** The FortiAI assistant creates a one-to-one mapping between the masked and unmasked data. **4.** The FortiAI assistant sends the masked data to the LLM where the request is processed. **5.** When the result is returned, FortiAI receives the masked data from the LLM, and a reverse mapping is performed. **6.** The private data is returned to the user unmasked in the assistant's response.

## Using a web proxy for FortiAI traffic

As of FortiManager 8.0.1, FortiAI on FortiManager supports web proxy deployment for environments that require a proxy server connection to the Internet.

You can configure the web proxy settings on FortiManager to route FortiAI traffic through the proxy.

FortiAI traffic requires tunnel mode. Proxy mode is not supported for FortiAI traffic.

FortiManager can only have one proxy server configuration.

**To configure FortiManager web proxy settings using the GUI:**

**1.** Go to *System Settings > Advanced > Miscellaneous Settings*. **2.** Enable *Use Web Proxy*. **3.** Configure the following settings:

| **Proxy Mode** | FortiAI traffic requires Tunnel mode. • **Tunnel mode**: Sets up an encapsulated path and forwards packets through it. The FortiManager issues a CONNECT request to the proxy, and the proxy relays the TCP session without terminating it. • **Proxy mode**: Terminates the connection at the proxy and re- originates it on behalf of the client. Proxy mode is not supported for FortiAI traffic. Proxy mode is not supported for FortiAI traffic. |
|---|---|

> Proxy mode is not supported for FortiAI traffic.

| **Address** | Enter the address of the proxy server, for example `proxy.example.com`. |
|---|---|
| **Port** | Enter the port the proxy server listens on (default = 1080). This is not the destination port used to reach the FortiAI server; FortiAI traffic uses TLS over TCP/443 through the CONNECT tunnel regardless of this setting. |
| **User Name** | If authentication is required by the proxy server, provide a user name. |
| **Password** | If authentication is required by the proxy server, provide a password. |

<!-- page 989 -->

**4.** Click *Apply*.

**To configure FortiManager web proxy settings using the CLI:**

Use the following command in the FortiManager CLI:

```
config system web-proxy
   set status enable
   set mode tunnel
   set address <proxy address>
   set password <passwd>
   set port <integer>
   set username <string>
end
```

FortiAI traffic requires tunnel mode. Proxy mode is not supported for FortiAI traffic.

For more information about the variables, see the FortiManager CLI Reference.

### Example: Deploying FortiManager FortiAI behind a web proxy

This example demonstrates how FortiManager can send FortiAI traffic through a web proxy, and verifies that the FortiAI feature connects, receives entitled tokens, and responds correctly.

This example uses a FortiProxy configured in explicit mode as the web proxy.

**To use FortiManager FortiAI deployed behind a web proxy:**

**1.** On FortiProxy, enable and configure explicit proxy mode. Create a policy to allow explicit proxy traffic through the FortiProxy.

<!-- page 990 -->

For more information, see the FortiProxy Administration Guide. **2.** On FortiManager, configure the web proxy server settings so that FortiAI traffic is routed through the proxy. The following example configures this setting in the FortiManager CLI, and includes values where the web proxy server (FortiProxy) IP address is `10.254.18.246` and it listens on port `8080`.

```
config system web-proxy
    set status enable
    set address "10.254.18.246"
    set port 8080
    set mode tunnel
end
```

### Troubleshooting

If the FortiAI feature does not connect through the proxy, verify the following:

- The web proxy settings on FortiManager are enabled and point to the correct proxy server IP address and port. The web proxy is configured in tunnel mode. Proxy mode is not supported for FortiAI traffic.

- The proxy policy allows traffic from the FortiManager.

- The FortiAI feature is enabled and the device holds the required entitlements.

<!-- page 991 -->
