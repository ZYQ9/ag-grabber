---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Agentless VPN"
title: "Quick Connection tool"
pages: [3211, 3212]
---

# Quick Connection tool

<!-- page 3211 -->

The *Quick Connection* tool allows a user to connect to a resource when it is not a predefined bookmark. The tool allows the user to specify the type of server and the URL or IP address of the host.

**To connect to a resource:**

**1.** After logging in to Agentless VPN web portal, under *Quick Connection*, click *Configure & launch*. **2.** Select the desired *Protocol type*, and enter the required information, such as the IP address or URL of the host. **3.** Click *Launch*.

In a VNC session, to send Ctrl+Alt+Del, press *F8* then select *Send Ctrl-Alt-Delete*.

## RDP sessions

Some Windows servers require that a specific security be set for RDP sessions, as opposed to the standard RDP encryption security. For example, Windows 10 requires that TLS be used.

<!-- page 3212 -->

You can specify a location option if the remote computer does not use the same keyboard layout as your computer by appending it to the *Host* field using the following format: `<IP address> -m <locale>`

The available options are:

| ar | Arabic | fr-be | Belgian French | no | Norwegian |
|---|---|---|---|---|---|
| da | Danish | fr-ca | Canadian French | pl | Polish |
| de | German | fr-ch | Swiss French | pt | Portuguese |
| de-ch | Swiss German | hr | Croatian | pt-br | Brazilian Portuguese |
| en-gb | British English | hu | Hungarian | ru | Russian |
| en-uk | UK English | it | Italian | sl | Slovenian |
| en-us | US English | ja | Japanese | sv | Sudanese |
| es | Spanish | lt | Lithuanian | tk | Turkmen |
| fi | Finnish | lv | Latvian | tr | Turkish |
| fr | French | mk | Macedonian |  |  |
