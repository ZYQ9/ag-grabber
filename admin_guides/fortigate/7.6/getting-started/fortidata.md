---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Getting started"
title: "FortiData"
pages: [121, 124]
---

# FortiData

<!-- page 121 -->

FortiData is a data security product for discovering, classifying, and labeling files with sensitive data within your file storage system. Integration of FortiData with FortiGate lets you configure FortiGate to pass the fingerprint of transferred files to FortiData to check the label of the file. The labeling result is then returned and used for DLP processing in FortiGate policies

Integration requires FortiData 7.6.1 or later and FortiOS 7.6.4 or later. See the *FortiData Administration Guide* for more information about FortiData.

Following is a summary of information available to integrate FortiData with FortiOS:

**1.** On FortiData, configure a fabric connector to FortiGate, and add FortiGate as an allowed device. See Connecting FortiData to FortiGate on page 122.

<!-- page 122 -->

**2.** On FortiGate, enable FortiData and establish a connection with FortiData. See Connecting to FortiData on page 4222. **3.** On FortiData, discover, classify, and label files with sensitive data in a file storage system. See the *FortiData* *Administration Guide* for information. **4.** Configure FortiGate to use the FortiData labels. See FortiData labels on page 2603.

## Connecting FortiData to FortiGate

On FortiData 7.6.1 or later, configure a fabric connector for FortiGate, identify a TLS certificate, and configure the HTTP2 service. Add FortiGate as an allowed device in FortiData.

After configuring the fabric connector in FortiData and adding FortiGate as an allowed device, go to FortiGate and complete the connection. See Connecting to FortiData on page 4222.

**To configure FortiData in the GUI:**

**1.** In FortiData on the *Fabric > Connector* page, enable security fabric, specify the details of the FortiGate, and click *SAVE*.

The authorization status is shown as *Pending Authorized* at this point as the FortiGate configuration is not complete yet. **2.** On the *System > Certificates* page, verify that at least one TLS certificate is listed. FortiData includes a default certificate that you can use.

<!-- page 123 -->

**3.** On the *Fabric > HTTP2 Service* page, ensure you have selected a valid certificate, which is required for the HTTPS connection between the FortiGate and FortiData. The default certificate will be used if you do not have any custom ones imported.

**To add FortiGate as an allowed device in the GUI:**

**1.** Go to *Fabric > HTTP2 Service*. **2.** Under *Settings*, click *ADD DEVICE*.

**3.** From the *Device Type* dropdown list, select *FortiGate*. **4.** In the *IPv4 Address / Ranges* field, enter `0.0.0.0/0` to allow all IP addresses, or enter a specific IP or IP range for the FortiGate to restrict access for security reasons.

<!-- page 124 -->

**5.** From the *Associated Scan Policies* dropdown list, select the desired scan policy, or create a new one. **6.** Configure any advanced settings as needed to narrow down the file types and size to scan. **7.** Click *Save*.
