---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "FortiAI"
title: "FortiAI data privacy"
pages: [458, 462]
---

# FortiAI data privacy

<!-- page 458 -->

This topic provides a brief summary for understanding. For complete information, see the FortiAnalyzer AI Transparency Note.

FortiAnalyzer and FortiAI protects your data by using a multi-layered approach of function callbacks, data masking, and a secure proxy to a private large language model (LLM) hosted in Fortinet's data centers.

**Function Callback**: Your prompts are sent to the Fortinet-hosted LLM, which generates a query that FortiAnalyzer can understand. This query is then executed on your local host, ensuring that results are processed locally.

**Data Masking**: Sensitive information such as IP addresses, MAC addresses, and usernames are automatically masked before being sent to the LLM, as the model does not need this data to form the query. When the function call returns to the local host, the data is unmasked.

For example:

- Prompt from Admin: "Give me the statistics of malware activities detected today from endpoint `192.168.50.20`?"

- Masked data sent from FortiAnalyzer: "Give me the statistics of malware activities detected today from endpoint `12.198.37.2`?"

In this example, `12.198.37.2` is an auto-generated, irrelevant IP address based on the session cookie.

Note that different values are masked using different methods within FortiAnalyzer; for instance, IP addresses are masked differently than usernames. The masked values also depend on the session cookie, ensuring that every session uses a different key to mask and protect data.

**FortiAI Proxy**: All FortiAI prompts pass through the Fortinet FortiAI proxy before reaching the LLM, where additional checks are performed to ensure your data is protected. Retrieval-augmented generation (RAG) is also used for accuracy and reliability.

**Example**

**1.** The Admin enters a prompt in the FortiAnalyzer FortiAI Assistant. For example: "How much YouTube did 192.168.4.199 watch today?" The question is passed through the FortiAI proxy. Sensitive data, such as the IP, is automatically masked before it leaves FortiAnalyzer. **2.** The Fortinet-hosted LLM analyzes the question, determining the correct function to answer the prompt. **3.** The LLM sends the function callback through the FortiAI proxy to FortiAnalyzer. **4.** FortiAnalyzer unmasks the data and queries the database according to the function callback. **5.** FortiAnalyzer replies to the Admin in the FortiAI Assistant. For example: "Here are today's statistics for IP 192.168.4.199 access to YouTube based on the logs:

- Log Count: 1803

- Percentage of Total: 99.83%

- Total Sent Bytes: 10.5 MB

- Average Session Duration: 00h 01m 52s

<!-- page 459 -->

If there is further need to protect data from administrators, including the FortiAI users, you can also use the *Privacy Masking* feature in administrator profiles. This feature allows you to encrypt and anonymize data for administrators, further protecting user privacy according to your requirements. For more information, see Privacy Masking on page 629.

## Using a web proxy for FortiAI traffic

As of FortiAnalyzer 8.0.1, FortiAI on FortiAnalyzer supports web proxy deployment for environments that require a proxy server connection to the Internet.

You can configure the web proxy settings on FortiAnalyzer to route FortiAI traffic through the proxy.

FortiAI traffic requires tunnel mode. Proxy mode is not supported for FortiAI traffic.

FortiAnalyzer can only have one proxy server configuration.

**To configure FortiAnalyzer web proxy settings using the CLI:**

Use the following command in the FortiAnalyzer CLI:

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

<!-- page 460 -->
FortiAI traffic requires tunnel mode. Proxy mode is not supported for FortiAI traffic.

For more information about the variables, see the FortiAnalyzer CLI Reference.

This feature cannot be configured in the FortiAnalyzer GUI.

### Example: Deploying FortiAnalyzer FortiAI behind a web proxy

This example demonstrates how FortiAnalyzer can send FortiAI traffic through a web proxy, and verifies that the FortiAI feature connects, receives entitled tokens, and responds correctly.

This example uses a FortiProxy configured in explicit mode as the web proxy.

**To use FortiAnalyzer FortiAI deployed behind a web proxy:**

**1.** On FortiProxy, enable and configure explicit proxy mode. Create a policy to allow explicit proxy traffic through the FortiProxy.

<!-- page 461 -->

For more information, see the FortiProxy Administration Guide. **2.** On FortiAnalyzer, configure the web proxy server settings so that FortiAI traffic is routed through the proxy. The following example configures this setting in the FortiAnalyzer CLI, and includes values where the web proxy server (FortiProxy) IP address is `10.254.18.246` and it listens on port `8080`.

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

- The web proxy settings on FortiAnalyzer are enabled and point to the correct proxy server IP address and port. The web proxy is configured in tunnel mode. Proxy mode is not supported for FortiAI traffic.

- The proxy policy allows traffic from the FortiAnalyzer.

- The FortiAI feature is enabled and the device holds the required entitlements.

<!-- page 462 -->
