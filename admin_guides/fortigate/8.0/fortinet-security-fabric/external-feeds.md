---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Fortinet Security Fabric"
title: "External feeds"
pages: [5299, 5349]
---

# External feeds

<!-- page 5299 -->

The FortiGate dynamically imports an external list from an HTTP/HTTPS server in the form of a plain text file. The imported list is then available as an external feed, which can be used to enforce special security requirements, such as long-term policies to always allow or block access to certain websites, or short-term requirements to block access to known compromised locations. The external feeds are dynamically synchronized and are updated periodically so that any changes are immediately imported by FortiOS.

If the FortiGate loses connectivity with the external server, the external feed will continue to function despite the *Connection Status* error or reboot. However, the external feed will not be updated and no new entries will be added until the connection is re-established.

FortiOS also supports STIX/TAXII format. See STIX format for external feeds on page 5330 for more information.

There are five types of external feeds:

| **FortiGuard** **Category** | The FortiGate dynamically imports a text file from an external server, which contains one URL per line. See FortiGuard category external feed on page 5313 for more information. |
|---|---|
| **IP Address** | The FortiGate dynamically imports a text file from an external server, which contains one IP/IP range/subnet per line. See IP address external feed on page 5316 for more information. |
| **Domain Name** | The FortiGate dynamically imports a text file from an external server, which contains one domain per line. Simple wildcards are supported. See Domain name external feed on page 5320 for more information. |
| **MAC Address** | The FortiGate dynamically imports a text file from an external server, which contains one MAC address, MAC range, or MAC OUI per line. See MAC address external feed on page 5322 for more information. |
| **Malware Hash** | The FortiGate dynamically imports a text file from an external server, which contains one hash per line in the format `<hex hash> [optional hash description]`. Each line supports MD5, SHA1, and SHA256 hex hashes. See Malware hash external feed on page 5324 for more information. |

<!-- page 5300 -->

Additionally, the EMS external feed is integrated with FortiClient EMS, but it is not configured in the same way as the preceding feeds:

| **EMS External Feed** | A FortiGate can pull malware external feeds from FortiClient EMS, which in turn receives malware hashes detected by FortiClient. The malware hash can be used in an antivirus profile when AV scanning is enabled with block or monitor actions. See Malware external feed from EMS on page 2585 for an example. |
|---|---|

FortiManager can host external feeds. See External resources in the FortiManager Administration Guide.

## External resources file format

File format requirements for a HTTP/HTTPS external resources file:

- The file is in plain text format with each URL list, IP address, domain name, or malware hash occupying one line. Comments can be added by using the number sign, for example: `# This is a test`.

- The file is limited to a maximum size and entry limit, based on the device model; see External resource entry limit on page 5301.

- The external resources update period can be set to 1 minute, hourly, daily, weekly, or monthly (43200 min, 30 days).

- The external resources type as category (URL list) and domain (domain name list) share the category number range 192 to 221 (total of 30 categories).

- There is no duplicated entry validation for the external resources file (entry inside each file or inside different files).

- If the number of entries exceed the limit, a warning is displayed. Additional entries beyond the threshold will not be loaded.

For URL list (type = category):

- The scheme is optional, and will be truncated if found; https:// and http:// are not required.

- Wildcards are allowed at the beginning or end or the URL, for example: *.domain.com or domain.com.*.

- IDN and UTF encoding URL are supported .

- The URL can be an IPv4 or IPv6 address. An IPv6 URL must be in [ ] format.

- If using an IP address, it cannot be a private IP address.

For IP address list (type = address):

- The IP address can be a single IP address, subnet address, or address range. For example, 192.168.1.1, 192.168.10.0/24, or 192.168.100.1-192.168.100.254.

<!-- page 5301 -->

- The address can be an IPv4 or IPv6 address. An IPv6 address does not need to be in [ ] format.

For domain name list (type = domain):

- Simple wildcards are allowed in the domain name list, for example: *.test.com.

- IDN (international domain name) is supported.

For MAC address list (type = mac-address):

- The MAC address can be a single MAC address, MAC OUI, or MAC range. For example, 01:01:01:01:01:01, 8c:aa:b5, or 01:01:01:01:01:01-01:01:02:50:20:ff.

- The hexadecimal digits in MAC address must only be separated by colons.

For malware hash list (type = malware):

- The malware hash list follows a strict format in order for its contents to be valid. Malware hash signature entries must be separated into each line. A valid signature must follow this format:

```
# MD5 Entry with hash description
aa67243f746e5d76f68ec809355ec234
                                  md5_sample1
# SHA1 Entry with hash description
a57983cb39e25ab80d7d3dc05695dd0ee0e49766
                                          sha1_sample2
# SHA256 Entry with hash description
ae9bc0b4c5639d977d720e4271da06b50f7c60d1e2070e9c75cc59ab30e49379
                                                                 sha256_sample1
# Entry without hash description
0289b0d967cb7b1fb1451339c7b9818a621903090e0020366ab415c549212521
# Invalid entries
7688499dc71b932feb126347289c0b8a_md5_sample2
7614e98badca10b5e2d08f8664c519b7a906fbd5180ea5d04a82fce9796a4b87sha256_sample3
```

**To determine the external resource table size limit for your device:**

```
# print tablesize
...
system.external-resource: 0 256 0 4
...
```

In this example, a FortiGate 60E has no global limit and a per-VDOM limit of 256. The total number of feeds is determined by the device’s available memory, with no fixed maximum imposed.

## External resource entry limit

The external resource entry limit is global, and file size restrictions change according to the device model. If VDOMs are enabled, global entries are counted first, then VDOM entries in alphabetical order based on the VDOMs' names.

If more than the maximum number of entries are added, the most recently added entries are truncated unless the order is manually changed. The entry order can be changed using the `move` CLI command. For example:

<!-- page 5302 -->

```
config system external-resource
    move "entry2" before "entry1"
end
```

The maximum number of each type of entry and the file size limit for each model range are as follows:

|  | **High-End (Data** **Center)** | **Mid-Range (Campus)** | **Entry-Level (Branch)** |
|---|---|---|---|
| **Category** | 2 000 000 | 300 000 | 150 000 |
| **IP address** | 5 000 000 | 1 000 000 | 300 000 |
| **Domain** | 5 000 000 | 3 000 000 | 1 000 000 |
| **MAC** | 1 000 000 | 1 000 000 | 1 000 000 |
| **File size limit (MB)** | 128 | 64 | 32 |

For example, a FortiGate 601E, a mid-range device, is configured as follows:

- global VDOM: One external feed, g-category-push, with one entry.

- root VDOM: One external feed, r-category-push, with one entry.

- vd1 VDOM: Two external feeds, v-category-300000 with 300000 entries first, and v-category-push with one entry second.

- vd2 VDOM: One external feed, z-category-push, with one entry.

There are more than 300000 entries, so some of the entries will be truncated.

- The global VDOM is counted first, so its entry is kept:

```
FGT (global)# diagnose sys external-resource stats
name: g-category-push; uuid_idx: 606; type: category; update_method: push; total lines: 1;
valid lines: 1; error lines: 0; used: no; buildable: 1; total in count file: 1;
```

- The root VDOM is alphabetically before the vd1 and vd2 VDOMs, so its entry is kept:

```
FGT (root)# diagnose sys external-resource stats
name: g-category-push; uuid_idx: 606; type: category; update_method: push; total lines: 1;
valid lines: 1; error lines: 0; used: no; buildable: 1; total in count file: 1;
name: r-category-push; uuid_idx: 746; type: category; update_method: push; total lines: 1;
valid lines: 1; error lines: 0; used: no; buildable: 1; total in count file: 1;
```

- The vd1 VDOM is next alphabetically. The maximum number of entries is 300000, so 299998 entries from the v-category-3000000 external feed are kept, and no entries from the v-category-push feed:

```
FGT (vd1)# diagnose sys external-resource stats
name: g-category-push; uuid_idx: 606; type: category; update_method: push; total lines: 1;
valid lines: 1; error lines: 0; used: no; buildable: 1; total in count file: 1;
name: v-category-300000; uuid_idx: 863; type: category; update_method: feed; truncated total
lines: 300000; valid lines: 299999; error lines: 1; used: no; buildable: 299998; total in
count file: 300000;
name: v-category-push; uuid_idx: 868; type: category; update_method: push; total lines: 1;
valid lines: 1; error lines: 0; used: yes; buildable: 0; total in count file: 1;
```

<!-- page 5303 -->
- The vd2 VDOM is last alphabetically and the maximum number of entries has already been reached, so all of its entries are truncated:

```
FGT (vd2)# diagnose sys external-resource stats
name: g-category-push; uuid_idx: 606; type: category; update_method: push; total lines: 1;
valid lines: 1; error lines: 0; used: no; buildable: 1; total in count file: 1;
name: z-category-push; uuid_idx: 989; type: category; update_method: push; total lines: 1;
valid lines: 1; error lines: 0; used: no; buildable: 0; total in count file: 1;
```

## Configuring an external feed

An external feed can be configured on the *Security Fabric > External Connectors* page. After clicking *Create* *New*, there are five external feed options available: *FortiGuard Category*, *IP Address*, *Domain Name*, *MAC* *Address*, and *Malware Hash*. When configuring the external feed settings, the *Update method* can be either a pull method (*External Feed*) or a push method (*PUSH API*).

This topic includes example external feed configurations:

- Configuring an external feed with an external feed update

- Configuring external feed authentication

- Configuring an external feed with a push API update

- Configuring mTLS client certification on page 5311

When multi-VDOM mode is enabled, external feed connectors can be defined in the global VDOM or within a VDOM. See External feed connectors per VDOM on page 5326 for example configurations.

### Configuring an external feed with an external feed update

The external feed will periodically fetch entries from the URI using HTTP or HTTPS.

**To configure the external feed in the GUI:**

**1.** Go *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, select the required feed type. **3.** Configure the connector settings:

| **Status** | Enable/disable the connector. |
|---|---|
| **Name** | Enter a name for the external feed connector. |
| **Update method** | Select *External Feed*. |
| **URL of external resource** | Enter the link to the external resource file. HTTP, HTTPS, and STIX protocols are supported. |
| **HTTP basic authentication** | Enable/disable basic HTTP authentication. When enabled, enter the username and password in the requisite fields. See Configuring external feed authentication for more information. |
| **Refresh Rate** | The time interval to refresh the external resource, in minutes (1 - 43200, default = 5). The applicable external feed will be triggered to refresh between 0 minutes and the configured value. When the refresh is triggered, if another task is being processed be the schedule worker, the refresh task will be added to the queue. |
| **Comments** | Optionally, enter a description of the connector. |

<!-- page 5304 -->

**4.** Click *OK*.

**To configure the external feed in the CLI:**

```
config system external-resource
    edit <name>
        set status {enable | disable}
        set type {category | address | domain | malware}
        set update-method {feed | push}
        set category <integer, 192-221>
        set username <string>
        set password <string>
        set client-cert-auth {enable | disable}
        set comments <string>
        *set resource <resource-uri>
        set user-agent <string>
        set server-identity-check {none | basic | full}
        *set refresh-rate <integer>
        set source-ip <ip address>
        set source-ip-interface <string>
        set interface-select-method {auto | sdwan | specify}
    next
end
```

The parameter marked with an asterisk (*) is mandatory and must be filled in. The `category` parameter must be set when the `type` is either `category` or `domain`. Other parameters have either default values or are optional.

To improve the security of the connection, it is recommended to enable server certificate validation (`server-identity-check`) either in basic or full mode.

### Configuring external feed authentication

External feed connectors support username and password authentication.

The *HTTP basic authentication* field is only visible when the *Update method* is set to *External Feed*.

<!-- page 5305 -->

**To enable username and password authentication in an external feed connector:**

**1.** Go *Security Fabric > External Connectors*. **2.** Click *Create New*, or edit an existing external feed connector. **3.** Enable *HTTP basic authentication*. **4.** Enter the *Username* and *Password*.

**5.** Click *OK*.

### HTTP header

Additional headers can be included in the `user-agent` field. Use `\r\n` to separate the URL headers, for example:

```
# set user-agent "Firefox\r\nheader1: test1\r\nheader2: test2"
```

Sample request:

```
HTTP request: http
GET /filetypes/test.tar.gz HTTP/1.1
Host: 172.17.219.10
User-Agent: Firefox
header1: test1
header2: test2
Accept: */*
Connection: close
```

External feed connectors use this functionality to support authentication using an API key. The API key authentication can only be configured in the CLI with the `set user-agent` command. The API key must be appended with user-agent in the following format: `“user-agent\r\nAPI-Key:SecretAPIkey”`. API keys are typically used for programmatic access to the resource by an authorized requester. See What Is an API Key in the Fortinet Cyber Glossary for more information.

<!-- page 5306 -->

**To enable API key authentication in an external feed connector:**

**1.** Configure the external feed. See Configuring an external feed with an external feed update on page 5303. **2.** Configure the user-agent with an API key:

```
config system external resources
    edit <name>
        set user-agent "Firefox\r\nAPI-Key:abcdef12345"
    next
end
```

See Using the AusCERT malicious URL feed with an API key on page 5332 for an example.

### Configuring an external feed with a push API update

The external feed receives entry updates from webhook requests to the FortiGate REST API. This method provides the code samples needed to perform add, remove, and snapshot operations.

In the following example, a *FortiGuard Category* external feed is used to show the different API push options. A FortiGuard license is required when using a *FortiGuard Category* external feed in a web filter profile in a policy in NGFW profile or policy mode.

**To configure the external feed in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, click *FortiGuard Category*. **3.** Enter a name. **4.** Set the *Update method* to *Push API*. **5.** Click *OK*. The *External Feed Push API Information* pane opens that contains the following fields:

- *URL*: the FortiGate's API URL to call in order to perform the update.

- *API admin key*: when an API administrator user is configured on the FortiGate, an *API admin key* will be associated with the API administrator. Input the API key to see the final cURL request.

- *Push command*: select one of three push methods.

<!-- page 5307 -->

- *Add*: add the specified entries to the external feed.

- *Remove*: remove the specified entries from the external feed.

- *Snapshot*: replace the external feed with all specified entries.

<!-- page 5308 -->

- *Entries*: enter the entries separated by a comma (,) to be applied to the FortiGuard Category external feed list.

- *Sample cURL request*: copy this cURL command to perform the push API update on the FortiGate against the list (*cccccccc*). See REST API administrator on page 4174 for more information. **6.** Copy the content in the *Sample cURL request* field (*Add* is used in this example). **7.** Click *OK*. **8.** On a client, generate the API request for the external feed.

**To configure the external feed in the CLI:**

```
config system external-resource
    edit "cccccccc"
        set update-method push
        set category 201
    next
end
```

**To use the API in the CLI:**

```
# diagnose system external-resource {push-add | push-remove | push-snapshot} <ext_name> <entry>
```

**To use the API with a JSON file:**

```
# diagnose sys external-resource push-api-json-commands
{
  "commands": [ <Array: Mandatory>
    { <Object: Mandatory>
         "name": <String: Mandatory, Example: "AWS_MALWARE_FEED">
      "command": <String: mandatory, Options: "add", "remove", "snapshot">,
      "entries": [ <Array: Mandatory>
        <String: Mandatory, Example: "10.100.1.1">
      ]
    }
  ]
}
```

<!-- page 5309 -->
**Sample:**

```
# diagnose sys external-resource push-api-json-commands '{"commands":
[{"name":"test","command":"add","entries":["10.10.10.1","10.10.10.2"]},
{"name":"test","command":"whatever","entries":["10.10.10.3","10.10.10.4"]}]}'
command returned: EXT_RESOURCE_PUSH_CMD_RETURN_OK
Returned json:
[
  {
    "name":"test",
    "command":"add",
    "status":"success"
  },
  {
    "name":"test",
    "command":"whatever",
    "error":"Invalid command.",
    "status":"error"
  }
]
```

**To use the API with a Postman REST client:**

**1.** Create an API administrator in FortiOS with write access. **2.** Ensure the API token is generated. **3.** Configure the external resource list as needed. **4.** In the Postman client, create a new request, set the HTTP method to *POST*, enter the URL. **5.** Configure the access token using one of the following methods:

- To use the bearer token: click the *Authorization* tab, set the *Type* to *Bearer*, and enter the REST API administrator token.

- To use the access_token parameter: click the *Params* tab and enter the access_token key-value pair (*access_token* and *<key>*). **6.** Click the *Body* tab and configure the following: **a.** Select *raw* and set the input type to *JSON*. **b.** Insert the JSON data payload. **7.** Click *Send* to send the POST request. If there is a response, the response body appears. For example,

```
POST https://172.18.52.153/api/v2/monitor/system/external-resource/dynamic?access_
token=g1mnfs8bzxk5hf8Qwcz4kx7yn3jHmG&vdom=vd1
Content-Type: application/json
User-Agent: PostmanRuntime/7.29.2
Accept: */*
Postman-Token: 04e10736-190e-4119-92e1-04e91bf99c10
Host: 172.18.52.153
Accept-Encoding: gzip, deflate, br
Connection: keep-alive
Content-Length: 485
{
   "commands":[
      {
         "name":"ip",
         "command":"add",
         "entries":[
            "10.10.10.1",
            "10.10.10.2"
         ]
      },
      {
         "name":"fqdn",
         "command":"remove",
         "entries":[
            "10.10.10.1",
            "10.10.10.2"
         ]
      },
      {
         "name":"fortiguard",
         "command":"snapshot",
         "entries":[
            "10.10.10.1",
            "10.10.10.2"
         ]
      }
   ]
}
HTTP/1.1 200 OK
date: Fri, 22 Jul 2022 21:10:39 GMT
x-frame-options: SAMEORIGIN
content-security-policy: frame-ancestors 'self'
x-xss-protection: 1; mode=block
cache-control: no-cache, must-revalidate
content-length: 480
content-type: application/json
Connection: keep-alive
{
   "http_method":"POST",
   "results":[
      {
         "name":"ip",
         "command":"add",
         "status":"success"
      },
      {
         "name":"fqdn",
         "command":"remove",
         "status":"success"
      },
      {
         "name":"fortiguard",
         "command":"snapshot",
         "status":"success"
      }
   ],
   "vdom":"vd1",
   "path":"system",
   "name":"external-resource",
   "action":"dynamic",
   "status":"success",
   "serial":"FG6H1E5819900000",
   "version":"v7.2.1",
   "build":1254
}
```

<!-- page 5311 -->
### Viewing the update history

To review the update history of an external feed, go to *Security Fabric > External Connectors*, select a feed, and click *Edit*. The *Last Update* field shows the date and time that the feed was last updated.

Click *View Entries* to view the current entries in the list.

### Configuring mTLS client certification

Administrators can configure and define a trusted client certificate for mutual TLS (mTLS) authentication in the CLI. This enhances security for the external feed server when connecting to an HTTPS external resource.

During configuration of external resources, a client certificate can be configured that is signed and trusted by a remote mTLS server. When the server asks for client certification upon connection, FortiOS will use the configured client certificate in the TLS handshake process and pass the mTLS authentication.

<!-- page 5312 -->

If FortiOS cannot provide the correct certificate, the server may choose to deny or accept the connection based on its authentication protocol. Therefore, it is crucial to specify client certificate authentication when connecting to an mTLS server. This requirement does not apply if the server is not using mTLS.

**To configure client certification mTLS in the CLI:**

```
config system external-resource
    edit "mTLS"
        set type address
        set client-cert-auth enable
        set client-cert <mTLS_client>
        set resource <HTTPS external resource>
    next
end
```

**To configure client certification mTLS in the GUI:**

**1.** Go to *Security Fabric > External Connectors*. **2.** Click *Create New*. **3.** Select *External Feeds > IP Address*. **4.** Set the *Status* to *Enabled*. **5.** Enable *Client certificate authentication* and select the mTLS client certificate from the dropdown list.

If the mTLS client certificate has not yet been created, click *Create* and proceed with the configuration.

**6.** Configure other settings, as needed.

**7.** Click *OK*.

Logs related to the mTLS client certificate authentication can be found in *Log & Report > System Events > Logs*.

<!-- page 5313 -->

## FortiGuard category external feed

A FortiGuard category external feed is a dynamic list that contains URLs and is periodically updated from an external server. The list is stored in text file format on an external server. After the FortiGate imports this list, it becomes available as a category in the *Remote Categories* group of web filter profiles that can be used to block or monitor URLs matching this category. A category external feed can also be used solely or grouped with other categories to be used for exemptions within an SSL/SSH profile that performs full SSL inspection.

Multiple custom categories can be defined by creating a FortiGuard category external feed for each category.

Text file example:

```
http://example/com.url
https://example.com/url
http://example.com:8080/url
```

The file contains one URL per line. See External resources file format for more information about the URL list formatting style.

### Example configuration

In this example, a list of URLs is imported using the FortiGuard category external feed. The newly created external feed is set to block in the web filter profile, and the web filter profile is applied to a firewall policy. Any traffic that passes through the FortiGate and matches the URLs in the external feed list will be dropped.

**To configure a FortiGuard category external feed in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, click *FortiGuard Category*. **3.** Set the *Name* to *Custom-Remote-FGD*.

<!-- page 5314 -->

**4.** Set the *Update method* to *External Feed*. **5.** Set the *URL of external resource* to *https://192.168.10.13/Override_URLs.txt*. **6.** Configure the remaining settings as needed, then click *OK*. **7.** Edit the connector, then click *View Entries* to view the URL in the feed, which is https://www.facebook.com.

**To configure a FortiGuard category external feed in the CLI:**

```
config system external-resource
    edit "Custom-Remote-FGD"
        set type category
        set category 192
        set resource "https://192.168.10.13/Override_URLs.txt"
        set server-identity-check {none | basic | full}
    next
end
```

To improve the security of the connection, it is recommended to enable server certificate validation (`server-identity-check`) either in basic or full mode. By default, it is set to none.

**To apply a FortiGuard category external feed in a web filter profile:**

**1.** Go to *Security Profiles > Web Filter* and create a new web filter profile, or edit an existing one. **2.** Enable *FortiGuard Category Based Filter*. **3.** In the *Remote Categories* group, set the action for the *Custom-Remote-FGD* category to *Block*. **4.** Configure the remaining settings as needed, then click *OK*.

Selecting the *Allow* action for the *FortiGuard Category Based Filter* does not actually allow the category. It merely implies that no filter has been applied. We recommend avoid using the *Allow* action for remote categories, as it will not override the original action specified in the *FortiGuard Category Based Filter*. The *Monitor* and *Block* actions for remote categories can override the original action specified in the *FortiGuard Category Based Filter*.

<!-- page 5315 -->

**To apply the web filter profile in a firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and create a new policy, or edit an existing one. **2.** Configure the policy fields as required. **3.** Under *Security Profiles*, enable *Web Filter* and select the profile used in the previous procedure. **4.** Enable *Log Allowed Traffic*. **5.** Click *OK*.

URLs that match the FortiGuard category external feed list are rated as the FortiGuard category external feed, overriding their original domain rating. Use the FortiGuard Web Filter Lookup to check the original category of a URL.

**To view the web filer logs:**

**1.** Go to *Log & Report > Security Events* and select *Web Filter*. **2.** View the log details in the GUI, or download the log file:

```
1: date=2023-02-06 time=09:31:04 eventtime=1675704664795395841 tz="-0800" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="root" policyid=1
poluuid="e8b310ba-914f-51ed-9014-7b2a116f29ad" policytype="policy" sessionid=509983
srcip=172.20.120.13 srcport=54645 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" srcuuid="3342cb44-9140-51ed-5dbe-8e0787bedeec" dstip=157.240.3.35
dstport=443 dstcountry="United States" dstintf="port3" dstintfrole="wan" dstuuid="3342cb44-
9140-51ed-5dbe-8e0787bedeec" proto=6 httpmethod="GET" service="HTTPS"
hostname="www.facebook.com" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)
AppleWebKit/537.36 (KHTML, like Gecko) Chrome/64.0.3282.140 Safari/537.36 Edge/18.17763"
profile="default" action="blocked" reqtype="referral" url="https://www.facebook.com/"
referralurl="https://www.google.com/url?url=https://www.facebook.com/&q=facebook&rct=j&sa=X&so
urce=suggest&ct=res&oi=suggest_nav&usg=AOvVaw3XzIKieZE-CH5KqZaBe775&oq=facebook&gs_l=heirloom-
hp..0.5j0i512i433i131i10l3j0i512i433i10l3j0i512i433i131i10l2j0i512i433i10.1716.3397.0.5824.8.8
.0.0.0.0.85.609.8.8.0....0...1ac.1.34.heirloom-hp..0.8.608.798UUeJkbN0" sentbyte=527
rcvdbyte=0 direction="outgoing" msg="URL belongs to a denied category in policy"
ratemethod="domain" cat=192 catdesc="Custom-Remote-FGD"
```

Note that facebook.com, which was originally in the Social Networking category with a default action set to allow in the *FortiGuard Category Based Filter*, has been overridden by the block action of the remote category.

### Applying a FortiGuard category external feed in an SSL/SSH profile

A FortiGuard category external feed can be applied in an SSL/SSH profile where full SSL inspection mode is used. The external feed category can be selected in the exempt category list. HTTPS requests that match the URLs in the external feed list will be exempted from SSL deep inspection. This example uses the *Custom-* *Remote-FGD* external feed configured in the previous example.

**To configure the SSL/SSH profile:**

**1.** Go to *Security Profiles > SSL/SSH Inspection* and create a new profile, or edit an existing one. **2.** Set the *Inspection method* to *Full SSL Inspection*.

<!-- page 5316 -->

**3.** In the *Exempt from SSL Inspection* section, locate *Web categories*. Click the *+* and add *Custom-Remote-* *FGD* in the *FORTIGUARD CATEGORY EXTERNAL FEED* section. **4.** Enable *Log SSL exemptions*. **5.** Click *OK*.

**To apply the SSL/SSH inspection profile in a firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and create a new policy, or edit an existing one. **2.** Configure the policy fields as required. **3.** Under *Security Profiles*, set *SSL Inspection* to the profile used in the previous procedure. **4.** Enable *Log Allowed Traffic*. **5.** Click *OK*.

URLs that match the FortiGuard category external feed list are rated as the FortiGuard category external feed, overriding their original domain rating. Use the FortiGuard Web Filter Lookup to check the original category of a URL.

**To view the SSL logs:**

**1.** Go to *Log & Report > Security Events* and select *SSL*. **2.** View the log details in the GUI, or download the log file:

```
1: date=2023-02-06 time=11:23:54 eventtime=1675711434094550877 tz="-0800" logid="1701062009"
type="utm" subtype="ssl" eventtype="ssl-exempt" level="notice" vd="root" action="exempt"
policyid=1 poluuid="e8b310ba-914f-51ed-9014-7b2a116f29ad" policytype="policy" sessionid=531331
service="SSL" profile="custom-deep-inspection" srcip=172.20.120.13 srcport=52805
srccountry="Reserved" dstip=157.240.3.35 dstport=443 dstcountry="United States"
srcintf="port2" srcintfrole="undefined" dstintf="port3" dstintfrole="wan" srcuuid="3342cb44-
9140-51ed-5dbe-8e0787bedeec" dstuuid="3342cb44-9140-51ed-5dbe-8e0787bedeec" proto=17
tlsver="tls1.3" sni="www.facebook.com" cipher="0x1301" authalgo="ecdsa" kxproto="ecdhe"
eventsubtype="user-category" cat=192 catdesc="Custom-Remote-FGD" hostname="www.facebook.com"
msg="SSL connection is exempted based on user category rating.
```

## IP address external feed

An IP address external feed is a dynamic list that contains IPv4 and IPv6 addresses, address ranges, and subnets. The list is periodically updated from an external server and stored in text file format on an external server. After the FortiGate imports this list, it can be used as a source or destination in firewall policies, proxy policies, local-in policies, and ZTNA rules. It can also be used as an external IP block list in DNS filter profiles.

Text file example:

```
192.168.2.100
172.200.1.4/16
172.16.1.2/24
172.16.8.1-172.16.8.100
2001:0db8::eade:27ff:fe04:9a01/120
2001:0db8::eade:27ff:fe04:aa01-2001:0db8::eade:27ff:fe04:ab01
```

<!-- page 5317 -->
The file contains one IPv4 or IPv6 address, address range, or subnet per line. See External resources file format for more information about the IP list formatting style.

### Example configuration

In this example, a list of destination IP addresses is imported using the IP address external feed. The newly created external feed is then used as a destination in a firewall policy with the action set to deny. Any traffic that passes through the FortiGate and matches the defined firewall policy will be dropped.

Please note that the URI provided in the example is solely for demonstration purposes and does not represent a reliable list of well-maintained IP addresses. It is recommended that you utilize a URI of a reputable external IP list that is regularly updated.

**To configure an IP address external feed in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, click *IP Address*. **3.** Set the *Name* to *AWS_IP_Blocklist*. **4.** Set the *Update method* to *External Feed*. **5.** Set the *URL of external resource* to *https://blocklist-example.com/ip-blocklist/ip.txt*. **6.** Configure the remaining settings as required, then click *OK*. **7.** Edit the connector, then click *View Entries* to view the IP addresses in the feed.

**To configure an IP address external feed in the CLI:**

```
config system external-resource
   edit "AWS_IP_Blocklist"
      set type address
      set resource "https://blocklist-example.com/ip-blocklist/ip.txt"
      set server-identity-check {none | basic | full}
   next
end
```

<!-- page 5318 -->
To improve the security of the connection, it is recommended to enable server certificate validation (`server-identity-check`) either in basic or full mode. By default, it is set to none.

**To apply an IP address external feed in a firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and create a new policy, or edit an existing one. **2.** Configure the policy fields as required. **3.** In the *Destination* field, click the *+* and select *AWS_IP_Blocklist* from the list (in the *IP ADDRESS FEED* section). **4.** Set *Action* to *DENY*. **5.** Enable *Log Allowed Traffic*. **6.** Click *OK*.

### Applying an IP address external feed as an external IP block list in a DNS filter profile

An IP address external feed can be applied by enabling *External IP Block Lists* in a DNS filter profile. Any DNS query that passes through the FortiGate and resolves to any of the IP addresses in the external feed list will be dropped.

**To configure the DNS filter profile:**

**1.** Go to *Security Profiles > DNS Filter* and create a new profile, or edit an existing one. **2.** Enable *External IP Block Lists*. **3.** Click the *+* and select *AWS_IP_Blocklist* from the list. **4.** Click *OK*.

**To apply the DNS filter profile in a firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and create a new policy, or edit an existing one. **2.** Configure the policy fields as required. **3.** Under *Security Profiles*, enable *DNS Filter* and select the profile used in the previous procedure. **4.** Enable *Log Allowed Traffic*. **5.** Click *OK*.

IP addresses that match the IP address external feed list will be blocked.

**To view the DNS query logs:**

**1.** Go to *Log & Report > Security Events* and select *DNS Query*. **2.** View the log details in the GUI, or download the log file:

```
1: date=2023-02-06 time=15:06:50 eventtime=1675724810452621179 tz="-0800" logid="1501054400"
type="utm" subtype="dns" eventtype="dns-response" level="warning" vd="root" policyid=0
sessionid=555999 srcip=172.20.120.13 srcport=59602 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" dstip=172.20.120.12 dstport=53 dstcountry="Reserved" dstintf="root"
dstintfrole="undefined" proto=17 profile="default" xid=24532 qname="dns.google" qtype="A"
qtypeval=1 qclass="IN" ipaddr="208.91.112.55" msg="Domain was blocked because it is in the
domain-filter list" action="redirect" domainfilteridx=0 domainfilterlist="AWS_IP_Block_list"
```

<!-- page 5319 -->
### Applying an IP address external feed in a local-in policy

An IP address external feed can be applied as a source or destination in a local-in policy.

In this example, a previously created IP address external feed named *AWS_IP_Blocklist* is used as a source address in a local-in-policy. Any traffic originating from any of the IP addresses in the external feed list and destined for the FortiGate will be dropped.

**To apply an IP address external feed in a local-in policy:**

```
config firewall local-in-policy
    edit 1
        set intf "any"
        set srcaddr "AWS_IP_Blocklist"
        set dstaddr "all"
        set service "ALL"
        set schedule "always"
    next
end
```

**To test the configuration:**

**1.** From one of the IP addresses listed in IP address external feed (in this case 172.16.200.2), start a continuous ping to port1:

```
ping 172.16.200.1 –t
```

**2.** On the FortiGate, enable debug flow:

```
# diagnose debug flow filter addr 172.16.200.2
# diagnose debug flow filter proto 1
# diagnose debug enable
# diagnose debug flow trace start 10
```

**3.** The output of the debug flow shows that traffic is dropped by local-in policy 1:

```
id=65308 trace_id=11 func=print_pkt_detail line=5939 msg="vd-root:0 received a packet(proto=1,
172.16.200.2:0->172.16.200.1:2048) tun_id=0.0.0.0 from port1. type=8, code=0, id=0, seq=0."
id=65308 trace_id=11 func=init_ip_session_common line=6121 msg="allocate a new session-
0002f318, tun_id=0.0.0.0"
id=65308 trace_id=11 func=__vf_ip_route_input_rcu line=2012 msg="find a route: flag=80000000
gw-0.0.0.0 via root"
id=65308 trace_id=11 func=fw_local_in_handler line=545 msg="iprope_in_check() check failed on
policy 1, drop"
```

<!-- page 5320 -->
## Domain name external feed

A domain name external feed is a dynamic list that contains domains and periodically updates from an external server. The list is stored in a text file format on an external server. After the FortiGate imports this list, it becomes available as a category in the *Remote Categories* group of DNS filter profiles that can be used to block or monitor domains matching this category. Multiple custom categories can be defined by creating a domain name external feed for each category.

Text file example:

```
mail.*.example.com
*-special.example.com
www.*example.com
example.com
```

The file contains one domain name per line. See External resources file format for more information about the domain list formatting style.

### Example configuration

In this example, a list of domain names is imported using the domain name external feed. The newly created external feed is set to monitor in the DNS filter profile, and the DNS filter profile is applied to a firewall policy. Any traffic that passes through the FortiGate and matches any of the domain names in the external feed list will be monitored.

**To configure a domain name external feed in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, click *Domain Name*. **3.** Set the *Name* to *Domain_monitor_list*. **4.** Set the *Update method* to *External Feed*. **5.** Set the *URL of external resource* to *https://192.168.10.13/external_domain_list.txt*. **6.** Configure the remaining settings as required, then click *OK*. **7.** Edit the connector, then click *View Entries* to view the domain names in the feed (fortinet.com and example.com).

<!-- page 5321 -->

**To configure a domain name external feed in the CLI:**

```
config system external-resource
    edit "Domain_monitor_list”
        set type domain
        set category 194
        set resource "http://192.168.10.13/external_domain_list.txt"
        set server-identity-check {none | basic | full}
    next
end
```

To improve the security of the connection, it is recommended to enable server certificate validation (`server-identity-check`) either in basic or full mode. By default, it is set to none.

**To apply a domain name external feed in a DNS filter profile:**

**1.** Go to *Security Profiles > DNS Filter* and create a new DNS filter profile, or edit an existing one. **2.** Enable *FortiGuard Category Based Filter*. **3.** In the *Remote Categories* group, set the action for the *Domain_monitor_list* category to *Monitor*. **4.** Configure the remaining settings as needed, then click *OK*.

Selecting the *Allow* action for the *FortiGuard Category Based Filter* does not actually allow the category. It merely implies that no filter has been applied. We recommend avoid using the *Allow* action for remote categories, as it will not override the original action specified in the *FortiGuard Category Based Filter*. The *Monitor* and *Block* actions for remote categories can override the original action specified in the *FortiGuard Category Based Filter*.

**To apply the DNS filter profile in a firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and create a new policy, or edit an existing one. **2.** Configure the policy fields as required. **3.** Under *Security Profiles*, enable *DNS Filter* and select the profile used in the previous procedure. **4.** Enable *Log Allowed Traffic*. **5.** Click *OK*.

Domains that match the domain external feed list are rated as domain external feed, overriding their original domain rating. Use the FortiGuard Secure DNS Service to check the original category of a domain name.

**To view the DNS query logs:**

**1.** Go to *Log & Report > Security Events* and select *DNS Query*. **2.** View the log details in the GUI, or download the log file:

```
1: date=2023-02-03 time=10:44:16 eventtime=1675449856658521042 tz="-0800" logid="1501054802"
type="utm" subtype="dns" eventtype="dns-response" level="notice" vd="root" policyid=0
sessionid=265870 srcip=172.20.120.13 srcport=59662 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" dstip=172.20.120.12 dstport=53 dstcountry="Reserved" dstintf="root"
dstintfrole="undefined" proto=17 profile="default" xid=35624 qname="example.com" qtype="A"
qtypeval=1 qclass="IN" ipaddr="93.184.216.34" msg="Domain is monitored" action="pass" cat=194
catdesc="Domain_monitor_list"
2: date=2023-02-03 time=10:44:08 eventtime=1675449848683418535 tz="-0800" logid="1501054802"
type="utm" subtype="dns" eventtype="dns-response" level="notice" vd="root" policyid=0
sessionid=265537 srcip=172.20.120.13 srcport=57434 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" dstip=172.20.120.12 dstport=53 dstcountry="Reserved" dstintf="root"
dstintfrole="undefined" proto=17 profile="default" xid=31194 qname="fortinet.com" qtype="A"
qtypeval=1 qclass="IN" ipaddr="3.1.92.70, 52.220.222.172" msg="Domain is monitored"
action="pass" cat=194 catdesc="Domain_monitor_list"
```

<!-- page 5322 -->
Note that fortinet.com, which was originally in the Information Technology category with a default action set to allow in the *FortiGuard Category Based Filter*, has been overridden by the monitor action of the remote category.

## MAC address external feed

A MAC address external feed is a dynamic list that contains MAC addresses, MAC ranges, and MAC OUIs. The list is periodically updated from an external server and stored in text file format on an external server. After the FortiGate imports this list, it can be used as a source in firewall policies, proxy policies, and ZTNA rules. For policies in transparent mode or virtual wire pair policies, the MAC address external feed can be used as a source or destination address.

Text file example:

```
01:01:01:01:01:01
01:01:01:01:01:01-01:01:02:50:20:ff
8c:aa:b5
```

The file contains one MAC address, MAC range, or MAC OUI per line. See External resources file format for more information about the MAC list formatting style.

### Example configuration

In this example, a list of MAC addresses is imported using the MAC address external feed. The newly created external feed is then used as a source in a firewall policy with the action set to accept. Any traffic from the client MAC addresses that match the defined firewall policy will be allowed.

**To configure a MAC address external feed in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, click *MAC Address*. **3.** Set the *Name* to *MAC_List*. **4.** Set the *Update method* to *External Feed*.

<!-- page 5323 -->

**5.** Set the *URL of external resource* to *http://172.16.200.55/external-resources/Ext-Resource-Type-as-* *Address-mac-1.txt*. **6.** Configure the remaining settings as required, then click *OK*. **7.** Edit the connector, then click *View Entries* to view the MAC addresses in the feed.

**To configure a MAC address external feed in the CLI:**

```
config system external-resource
    edit "MAC_List"
        set type mac-
address
        set resource "http://172.16.200.55/external-resources/Ext-Resource-Type-as-Address-mac-
1.txt"
        set server-identity-check {none | basic | full}
    next
end
```

To improve the security of the connection, it is recommended to enable server certificate validation (`server-identity-check`) either in basic or full mode. By default, it is set to none.

**To apply a MAC address external feed in a firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and create a new policy, or edit an existing one. **2.** Configure the policy fields as required. **3.** In the *Source* field, click the *+* and select *MAC_List* from the list (in the *MAC ADDRESS FEED* section). **4.** Set *Action* to *ACCEPT*. **5.** Click *OK*.

**To apply a MAC address external feed in a firewall policy in the CLI:**

```
config firewall policy
    edit 1
        set name "MAC-traffic"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "MAC_List"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set profile-protocol-options "protocol"
        set nat enable
    next
end
```

<!-- page 5324 -->
**To verify the MAC addresses used in the firewall policy:**

```
# diagnose sys external-mac-resource list MAC_List
MAC ranges of uuid-idx 574 (num=1)
be:d1:6b:0d:20:61-be:d1:6b:0d:20:61
```

## Malware hash external feed

A malware hash external feed is a dynamic list that contains malware hashes and periodically updates from an external server. The list is stored in text file format on an external server. After the FortiGate imports this list, it is automatically used for virus outbreak prevention on antivirus profiles when *Use external malware block list* is enabled. Similar to FortiGuard outbreak prevention, the malware hash external feed is not supported in AV quick scan mode.

Text file example:

```
292b2e6bb027cd4ff4d24e338f5c48de
dda37961870ce079defbf185eeeef905 Trojan-Ransom.Win32.Locky.abfl
3fa86717650a17d075d856a41b3874265f8e9eab Trojan-Ransom.Win32.Locky.abfl
c35f705df9e475305c0984b05991d444450809c35dd1d96106bb8e7128b9082f Trojan-Ransom.Win32.Locky.abfl
```

The file contains one malware hash per line. See External resources file format for more information about the malware hash list formatting style.

For optimal performance, do not mix different hashes in the list. Only use one MD5, SHA1, or SHA256.

### Example configuration

In this example, a list of malware hashes is imported using the malware external feed. The newly created external feed is applied to an antivirus profile, and the antivirus profile is applied to a firewall policy. Any traffic that passes through the FortiGate and matches the malware hashes in the external feed list will be dropped.

<!-- page 5325 -->

**To configure a malware hash external feed in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, click *Malware Hash*. **3.** Set the *Name* to *AWS_Malware_Hash*. **4.** Set the *Update method* to *External Feed*. **5.** Set the *URL of external resource* to *https://s3.us-west-2.amazonaws.com/malware.txt*. **6.** Configure the remaining settings as required, then click *OK*. **7.** Edit the connector, then click *View Entries* to view the hash list.

**To configure a malware hash external feed in the CLI:**

```
config system external-resource
    edit "AWS_Malware_Hash"
        set type malware
        set resource "https://s3.us-west-2.amazonaws.com/malware.txt"
        set server-identity-check {none | basic | full}
    next
end
```

To improve the security of the connection, it is recommended to enable server certificate validation (`server-identity-check`) either in basic or full mode. By default, it is set to none.

**To apply a malware hash external feed in an antivirus profile:**

**1.** Go to *Security Profiles > AntiVirus* and create a new web filter profile, or edit an existing one. **2.** Enable *Use external malware block list*. **3.** Click the *+* and select *AWS_Malware_Hash* from the list. **4.** Configure the remaining settings as needed, then click *OK*.

**To apply the antivirus profile in a firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and create a new policy, or edit an existing one. **2.** Configure the policy fields as required.

<!-- page 5326 -->

**3.** Under *Security Profiles*, enable *AntiVirus* and select the profile used in the previous procedure. **4.** Set *SSL Inspection* to *deep-inspection* to inspect HTTPS traffic. **5.** Enable *Log Allowed Traffic*. **6.** Click *OK*.

**To view the antivirus logs:**

**1.** Go to *Log & Report > Security Events* and select *AntiVirus*. **2.** View the log details in the GUI, or download the log file:

```
1: date=2023-02-03 time=15:42:41 eventtime=1675467761491047388 tz="-0800" logid="0207008212"
type="utm" subtype="virus" eventtype="malware-list" level="warning" vd="root" policyid=1
poluuid="e8b310ba-914f-51ed-9014-7b2a116f29ad" policytype="policy" msg="Blocked by local
malware list." action="blocked" service="HTTP" sessionid=293915 srcip=172.20.120.13
dstip=192.168.10.13 srcport=53515 dstport=80 srccountry="Reserved" dstcountry="Reserved"
srcintf="port2" srcintfrole="undefined" dstintf="port3" dstintfrole="wan" srcuuid="3342cb44-
9140-51ed-5dbe-8e0787bedeec" dstuuid="3342cb44-9140-51ed-5dbe-8e0787bedeec" proto=6
direction="incoming" filename="test.jpg" quarskip="Quarantine-disabled"
virus="a1a74a39788854b75d454dc9c83c612b" viruscat="File Hash" dtype="external-blocklist"
filehash="a1a74a39788854b75d454dc9c83c612b" filehashsrc="AWS_Malware_Hash"
url="http://192.168.10.13/test.jpg" profile="default" agent="curl/7.55.1" httpmethod="GET"
analyticssubmit="false" crscore=10 craction=2 crlevel="medium"
```

**To verify the scanunit daemon:**

```
# diagnose sys scanunit file-hash list
malware 'a1a74a39788854b75d454dc9c83c612b' vf_id 0 uuid 15752 profile 'AWS_Malware_Hash'
description ''
```

The list of external hashes has been updated.

## External feed connectors per VDOM

When multi-VDOM mode is enabled, an external feed connector can be defined in global or within a VDOM. Global external feeds can be used in any VDOM, but cannot be edited within the VDOM. FortiGuard category and domain name-based external feeds have an added category number field to identify the external feed. The external feed name in global must start with `g-`. External feed names in VDOMs cannot start with `g-`.

FortiGuard category and domain name-based external feed entries must have a number assigned to them that ranges from 192 to 221. This number can be assigned to both external feed types. However, when a category number is used under a global entry, such as 192 with the name `g-cat-192`, this category number cannot be used in any other global or VDOM entries. If a category is used under a VDOM entry, such as 192 under VDOM1 with the name `cat-192`, the category 192 can be used in another VDOM or root with the name `cat-192`.

An external feed connector can only be used in profiles in the VDOM that it was created in. Global connectors can be used in all VDOMs.

Each VDOM can have a maximum of 256 external feed entries. But in total, a FortiGate can only have 511 external feed entries.

<!-- page 5327 -->

To improve the security of the connection, it is recommended to enable server certificate validation (`server-identity-check`) either in basic or full mode.

**To configure a FortiGuard category external feed connector under global in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, click *FortiGuard Category*. **3.** Enter a name that begins with `g-`. **4.** Configure the other settings as needed. **5.** Click *OK*.

**To configure a FortiGuard category external feed connector under global in the CLI:**

```
config
global
    config system external-resource
        edit "g-category"
            set status enable
            set type category
            set category 192
            set comments ''
            set resource "http://172.16.200.55/external-resource-test/513-FDGCategory.txt"
            set server-identity-check {none | basic | full}
            set refresh-rate 5
        next
    end
end
```

**To configure a domain name external feed connector under a VDOM in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, click *Domain Name*. **3.** Enter a name that does not begin with `g-`. **4.** Configure the other settings as needed. **5.** Click *OK*. The external feed connector created under global also appears, but it is not editable.

**To configure a domain name external feed connector under a VDOM in the CLI:**

```
config vdom
    edit
vd1
        config system external-resource
            edit "vd1-domain"
                set status enable
                set type domain
                set category 193
                set comments ''
                set resource "http://172.16.200.55/external-resource-test/513-Domain.txt"
                set server-identity-check {none | basic | full}
                set refresh-rate 5
            next
        end
    next
end
```

<!-- page 5328 -->
**To use an IP address external feed in a policy in the GUI:**

**1.** Configure an IP address connector in global: **a.** Go to *Security Fabric > External Connectors* and click *Create New*. **b.** In the *External Feeds* section, click *IP Address*. **c.** Enter a name that begins with `g-`. **d.** Configure the other settings as needed. **e.** Click *OK*. **2.** Configure an IP address connector in the VDOM (vd1): **a.** Go to *Security Fabric > External Connectors* and click *Create New*. **b.** In the *External Feeds* section, click *IP Address*. **c.** Enter a name that does not begin with `g-`. **d.** Configure the other settings as needed. **e.** Click *OK*. The external feed connectors created under global also appear, but they are not editable.

**3.** Configure the firewall policy in the VDOM (vd1): **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** For *Destination*, select *vd1-address*. Since this policy is configured under vd1, *g-address* can also be set as the destination.

<!-- page 5329 -->

**c.** Configure the other settings as needed. **d.** Click *OK*.

**To use an IP address external feed in a policy in the CLI:**

**1.** Configure the IP address connectors:

```
config global
    config system external-resource
        edit "g-address"
            set status enable
            set type address
            set username ''
            set comments ''
            set resource "http://172.16.200.55/external-resource-test/513-IP.txt"
            set server-identity-check {none | basic | full}
            set refresh-rate 5
        next
    end
end
config vdom
    edit vd1
        config system external-resource
            edit "vd1-address"
                set status enable
                set type address
                set comments ''
                set resource "http://172.16.200.55/external-resource-test/513-IP.txt"
                set user-agent "curl/7.58.0"
                set server-identity-check {none | basic | full}
                set refresh-rate 5
            next
        end
    next
end
```

**2.** In the VDOM, configure a firewall policy with the external address as the destination address:

<!-- page 5330 -->

```
config vdom
    edit
vd1
        config firewall policy
            edit 1
                set name "test"
                set srcintf "port10"
                set dstintf "port9"
                set srcaddr "all"
                set dstaddr "vd1-address"
                set action accept
                set schedule "always"
                set service "ALL"
                set profile-protocol-options "protocol"
                set nat enable
            next
        end
    next
end
```

Since this firewall policy is configured under `vd1`, `g-address` can also be set as the `dstaddr`.

## STIX format for external feeds

The FortiGate's external feeds support feeds that are in the STIX/TAXII format. Use the `stix://` prefix in the URI to denote the protocol.

All external feeds support the STIX format. In this example, a FortiGuard Category external feed in the STIX format is configured.

**To configure a FortiGuard Category external feed in the STIX format in the GUI:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** Select *FortiGuard Category* from the *External Feeds* section. **3.** Configure the connector:

- *Name*: *category-taxii*

- *Update method*: *External Feed*

- *URL of external resource*: *stix://limo.anomali.com/api/v1/taxii2/feeds/collections/200/objects/*

- *HTTP basic authentication*: Enable and enter the username and password, such as *guest* and *guest*.

<!-- page 5331 -->

**4.** Click *OK*. **5.** Edit the connector, and click *View Entries* in the right side bar to view the retrieved entries.

**To configure a FortiGuard Category external feed in the STIX format in the CLI:**

```
config system external-resource
    edit "category-taxii"
        set category 194
        set username "guest"
        set password guest
        set resource "stix://limo.anomali.com/api/v1/taxii2/feeds/collections/200/objects/"
        set server-identity-check {none| basic | full}
        set update-method feed
    next
end
```

<!-- page 5332 -->
To improve the security of the connection, it is recommended to enable server certificate validation (`server-identity-check`) either in basic or full mode. By default, `server-identity-check` is set to `none`.

If the connector is used in webfilter that blocks category 194, the traffic that matches the retrieved URLs, such as *rsiuk.co.uk*, is blocked:

```
1: date=2021-10-06 time=18:07:46 eventtime=1633568867163763708 tz="-0700" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vd1" policyid=1
sessionid=174974 srcip=10.1.100.12 srcport=48284 srcintf="port2" srcintfrole="undefined"
srcuuid="c6753ba2-231b-51ec-1675-090f2b5f1384" dstip=78.129.255.151 dstport=443 dstintf="port1"
dstintfrole="undefined" dstuuid="c6753ba2-231b-51ec-1675-090f2b5f1384" proto=6 service="HTTPS"
hostname="rsiuk.co.uk" profile="test" action="blocked" reqtype="direct" url="https://rsiuk.co.uk/"
sentbyte=75 rcvdbyte=0 direction="outgoing" msg="URL belongs to a denied category in policy"
method="domain" cat=194 catdesc="category-taxii"
```

## Using the AusCERT malicious URL feed with an API key

In this example, a list of malicious URLs is imported from AUSCERT, an Australian not for profit organization. See AUSCERT for more information.

The FortiGuard external feed is used to import the malicious URL feed by appending the API key to the user-agent. See HTTP header on page 5305 for more information. The newly created external feed is set to block in the web filter profile, and the web filter profile is applied to a firewall policy. Any traffic that passes through the FortiGate and matches the URLs in the external feed list will be dropped, and a replacement message will be shown.

**To configure the FortiGuard category external feed in the GUI:**

**1.** Go *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, select *FortiGuard Category*. **3.** Configure the following settings:

| **Status** | Enabled |
|---|---|
| **Name** | AusCERT_Feed |
| **Update method** | External Feed |
| **URL of external resource** | https://www.auscert.org.au/api/v1/malurl/combo-7-txt/ |

**4.** Click *OK*. **5.** In the CLI, enter the following:

<!-- page 5333 -->

```
config system external-resource
    edit "AusCERT_Feed"
        set user-agent "Firefox\r\nAPI-Key:SECRETAPIKEY"
    next
end
```

**6.** In the GUI, edit the connector and configure the remaining settings as needed, then click *OK*. **7.** Edit the connector again, and click *View Entries* in the right pane to view the URL list.

**To configure the FortiGuard category external feed in the CLI:**

```
config system external-resource
    edit "AusCERT_Feed"
        set category 194
        set resource "https://www.auscert.org.au/api/v1/malurl/combo-7-txt/"
        set user-agent "Firefox\r\nAPI-Key:SECRETAPIKEY"
    next
end
```

When configuring a FortiGuard category external feed in the GUI, the category is set automatically. When configuring an external feed in the CLI, the category must be set manually. The category must be unique and in the range of 192 - 221.

To improve the security of the connection, it is recommended to enable server certificate validation (`server-identity-check`) in either `basic` or `full` mode. By default, it is set to `none`.

**To apply the FortiGuard category external feed to a web filter profile:**

**1.** Go to *Security Profiles > Web Filter* and create a new web filter profile, or edit an existing one. **2.** Enable *FortiGuard category based filter*. **3.** In the *Remote Categories* group, set the action for the *AusCERT_Feed* category to *Block*. **4.** Configure the remaining settings as needed, then click *OK*.

**To apply the web filter profile in a firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and create a new policy, or edit an existing one. **2.** Configure the policy fields as required. **3.** Under *Security Profiles*, enable *Web Filter* and select the profile used in the previous procedure. **4.** Enable *Log Allowed Traffic*. **5.** Click *OK*.

URLs that match the FortiGuard category external feed list are rated as the category matching the corresponding FortiGuard category external feed, overriding their original domain rating.

<!-- page 5334 -->

**To verify that FortiGate is blocking URLs from the AusCERT feed list:**

**1.** Visit one of the URLs from the AusCERT_Feed list. A replacement message should be shown.

**2.** Go to *Log & Report > Security Events* and select *Web Filter*. **3.** View the log details in the GUI, or download the log file:

```
1: date=2023-04-11 time=14:18:02 eventtime=1681247882561766251 tz="-0700" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="root" policyid=1
poluuid="26540ed0-ae54-51ed-80eb-89af8af4d53f" policytype="policy" sessionid=3275
srcip=172.20.120.13 srcport=64151 srccountry="Reserved" srcintf="port2"
srcintfrole="undefined" srcuuid="3342cb44-9140-51ed-5dbe-8e0787bedeec" dstip=114.142.162.65
dstport=80 dstcountry="Australia" dstintf="port3" dstintfrole="wan" dstuuid="3342cb44-9140-
51ed-5dbe-8e0787bedeec" proto=6 httpmethod="GET" service="HTTP" hostname="pcmach.co.nz"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)
Chrome/112.0.0.0 Safari/537.36" profile="default" action="blocked" reqtype="direct"
url="http://pcmach.co.nz/" sentbyte=427 rcvdbyte=0 direction="outgoing" msg="URL belongs to a
denied category in policy" ratemethod="domain" cat=194 catdesc="AusCERT_Feed"
```

### Troubleshooting an external feed

In this example, the user entered the URL of external resource without the trailing slash. The following commands can be used to troubleshoot connectivity issues between a FortiGate and external resource:

```
diagnose debug app dnsproxy -1
diagnose debug app forticron -1
diagnose debug enable
```

This output shows that the DNS resolution is successful, indicating that the FortiGate has connectivity to the external server:

```
#diagnose debug app dnsproxy -1
[worker 0] dns_local_lookup()-2476: vfid=0, real_vfid=0, qname=www.auscert.org.au, qtype=1,
qclass=1, offset=36, map#=4 max_sz=512
[worker 0] dns_lookup_aa_zone()-608: vfid=0, fqdn=www.auscert.org.au
[worker 0] dns_send_request()-1398
[worker 0] dns_send_resol_request()-1234: orig id: 0xa002 local id: 0xa002
domain=www.auscert.org.au
[worker 0] dns_find_best_server()-595: found server: 96.45.46.46
…
id:0xa002 domain=www.auscert.org.au active
```

<!-- page 5335 -->
This output shows that the requested resource was missing a trailing slash:

```
#diagnose debug app forticron -1
fcron_timer_func()-23: Timer ext_upd fired
6745-before-init: fd=-1 name='ext-root.AusCERT_Feed' http_1=0 loc=0 state=send.body info=0-DNS
fail chunk=0 content-0=0 etag=0 csum=0 done=0 closed=0
    sync-0(len=0 note=0 err=0) buf-1(sz=8192 data=179 free=8013 pos=0 end=179 max=10485760)
6745-init-as: fd=-1 name='ext-root.AusCERT_Feed' http_1=0 loc=0 state=send.body info=0-None
chunk=0 content-0=0 etag=0 csum=0 done=0 closed=0
    sync-0(len=0 note=0 err=0) buf-1(sz=8192 data=0 free=8192 pos=0 end=0 max=10485760)
http_request_make()-2066: HTTP request: https
GET /api/v1/malurl/combo-7-txt HTTP/1.1
Host: www.auscert.org.au
User-Agent: Firefox
API-Key: <obfuscated>
Accept: */*
Connection: close
http_request_make()-2101: fcron_get_addr(www.auscert.org.au)
__update_ext()-187: Updating EXT 'AusCERT_Feed' with HTTP
fcron_update_ext_func()-611: update ver: 0
fcron_timer_func()-32: Timer ext_upd done
fcron_epoll_before_handle()-297: BEFORE READ fd 11 handle event 0x01 read 0xc55a40 epoll events
0x01
dns_parse_resp()-102: DNS www.auscert.org.au -> 54.253.78.74
dns_parse_resp()-102: DNS www.auscert.org.au -> 13.54.251.23
…
HTTP/1.1 301 Moved Permanently
…
Location: /api/v1/malurl/combo-7-txt/
```

After adding a trailing slash to the external resource URL, the connection is now working:

```
#diagnose debug app forticron -1
fcron_timer_func()-23: Timer ext_upd fired
2832-before-init: fd=-1 name='ext-root.AusCERT_Feed' http_1=0 loc=0 state=send.header info=0-None
chunk=0 content-0=0 etag=0 csum=0 done=0 closed=0
    sync-0(len=0 note=0 err=0) buf-0(sz=0 data=0 free=0 pos=0 end=0 max=10485760)
2832-init-as: fd=-1 name='ext-root.AusCERT_Feed' http_1=0 loc=0 state=send.header info=0-None
chunk=0 content-0=0 etag=0 csum=0 done=0 closed=0
    sync-0(len=0 note=0 err=0) buf-1(sz=8192 data=0 free=8192 pos=0 end=0 max=10485760)
http_request_make()-2066: HTTP request: https
GET /api/v1/malurl/combo-7-txt/ HTTP/1.1
Host: www.auscert.org.au
User-Agent: Firefox
API-Key: <obfuscated>
Accept: */*
Connection: close
…
HTTP/1.1 200 OK
```

<!-- page 5336 -->
These troubleshooting commands can be used to resolve a variety of issues. they are not limited to this specific use case.

## Apply external feed connectors as source addresses in central SNAT

FortiOS allows an IP address external feed to be applied as a source address in central SNAT. This enhancement allows for more dynamic and responsive network security configuration.

The IP address external feed can be applied in the GUI and the CLI:

- In the GUI, select an external feed object from the *Address External Feed* section when creating and editing a policy.

- In the CLI, the IP address external feed connector can be applied when configuring the `central-snat-map`.

### Example

In the following example, an external IP list external feed object will be created and used in a central SNAT map as the source address.

<!-- page 5337 -->

**To apply an external feed connector in central SNAT:**

**1.** Create an external feed IP list object:

```
config system external-resource
    edit "External-iplist-central-snat"
        set type address
        set resource "http://172.16.200.55/ip_list_test/test-external-iplist-central-snat.txt"
    next
end
```

The external feed list is as follows:

```
10.1.100.22
10.1.100.41
2000:10:1:100::22
2000:10:1:100::41
```

See IP address external feed on page 5316 for more information. **2.** Apply the external feed connector in a central SNAT map as the source address:

```
config firewall central-snat-map
    edit 1
        set type ipv6
        set srcintf "port2"
        set dstintf "port1"
        set orig-addr6 "External-iplist-central-snat"
        set dst-addr6 "all"
    next
    edit 2
        set srcintf "port2"
        set dstintf "port1"
        set orig-addr "External-iplist-central-snat"
        set dst-addr "all"
    next
end
```

**3.** Verify that the external feed connector has been applied and taken effect:

```
# diagnose firewall iprope list 10000d
policy index=2 uuid_idx=8391 action=accept
flag (8041100): nat sport use_src pol_stats
flag3 (80): best-route
flag4 (200): port-preserve
schedule()
cos_fwd=0  cos_rev=0
group=0010000d av=00000000 au=00000000 split=00000000
host=0 chk_client_info=0x0 app_list=0 ips_view=0
misc=0
zone(1): 8 -> zone(1): 7
dest(1): 0.0.0.0-255.255.255.255, uuid_idx=8031,
source external ip pool(1): 8390
service(1):
        [0:0x0:0/(0,65535)->(0,65535)] flags:0 helper:auto
# diagnose firewall iprope6 list 10000d
policy id: 1, group: 0010000d, uuid_idx=8163
  action: accept, schedule:
  cos_fwd=0 cos_rev=0
  flag (08041100): nat sport use_src pol_stats
  flag3(00000080): best-route
  shapers: / per_ip=
  sub_groups: av 00000000 auth 00000000 split 00000000 misc 00000000
  app_list: 0 ips_view: 0
  vdom_id: 0
  zone_from(1): 8
  zone_to(1): 7
  address_dst(1):
      all uuid_idx=8045
  source external ip pool(1):
      8390
  service(1):
      [0:0x0:0/(0,65535)->(0,65535)] helper:auto
  nat(0):
  nat_64(0):
```

<!-- page 5338 -->
The source external IP pool is attached.

```
# diagnose sys external-address-resource list
List of external address resources:
name:External-iplist-central-snat, uuid-idx:8390, num of ipv4/ipv6 ranges:2/2, used:yes
# diagnose sys external-address-resource list External-iplist-central-snat
IPv4 ranges of uuid-idx 8390 (num=2)
10.1.100.22-10.1.100.22
10.1.100.41-10.1.100.41
IPv6 ranges of uuid-idx 8390 (num=2)
2000:10:1:100::22-2000:10:1:100::22
2000:10:1:100::41-2000:10:1:100::41
```

The external IP list UUID index matches. **4.** Verify that sending packets from IP addresses included in the IP list will hit the central SNAT map and that SNAT will take effect: **a.** Send packets from an IPv4 address that is included in the IP list. In this example, the packets are sent from 10.1.100.41.

```
# diagnose sniffer packet any icmp 4
interfaces=[any]
filters=[icmp]
7.269689 port2 in 10.1.100.41 -> 172.16.200.55: icmp: echo request
7.269727 port1 out 172.16.200.6 -> 172.16.200.55: icmp: echo request
7.269850 port1 in 172.16.200.55 -> 172.16.200.6: icmp: echo reply
7.269861 port2 out 172.16.200.55 -> 10.1.100.41: icmp: echo reply
...
8 packets received by filter
0 packets dropped by kernel
```

<!-- page 5339 -->
SNAT will take effect. The outgoing packet is SNAT'd to the IP address of the port1 interface. **b.** Send packets from an IPv4 address that is not included in the IP list. In this example, the packets are sent from 10.1.100.11.

```
# diagnose sniffer packet any icmp 4
interfaces=[any]
filters=[icmp]
2.323329 port2 in 10.1.100.11 -> 172.16.200.55: icmp: echo request
2.323362 port1 out 10.1.100.11 -> 172.16.200.55: icmp: echo request
...
4 packets received by filter
0 packets dropped by kernel
```

SNAT will not take effect. **c.** Send packets from an IPv6 address that is included in the IP list. In this example, the packets are sent from 2000:10:1:100::41.

```
# diagnose sniffer packet any icmp6 4
interfaces=[any]
filters=[icmp6]
2.105798 port2 in 2000:10:1:100::41 -> 2000:172:16:200::55: icmp6: echo request seq 1
[flowlabel 0x204d4]
2.105844 port1 out 2000:172:16:200::6 -> 2000:172:16:200::55: icmp6: echo request seq 1
[flowlabel 0x204d4]
2.105959 port1 in 2000:172:16:200::55 -> 2000:172:16:200::6: icmp6: echo reply seq 1
[flowlabel 0xebd44]
2.105971 port2 out 2000:172:16:200::55 -> 2000:10:1:100::41: icmp6: echo reply seq 1
[flowlabel 0xebd44]
...
8 packets received by filter
0 packets dropped by kernel
```

SNAT will take effect. The outgoing packet is SNAT'd to the IPv6 address of the port1 interface. **d.** Send packets from an IPv6 address that is not included in the IP list. In this example, the packets are sent from 2000:10:1:100::11.

```
# diagnose sniffer packet any icmp6 4
interfaces=[any]
filters=[icmp6]
1.917946 port2 in 2000:10:1:100::11 -> 2000:172:16:200::55: icmp6: echo request seq 1
1.917979 port1 out 2000:10:1:100::11 -> 2000:172:16:200::55: icmp6: echo request seq 1
...
8 packets received by filter
0 packets dropped by kernel
```

SNAT will not take effect.

<!-- page 5340 -->

## Hashed URL and SNI list for Web Filter profiles

FortiOS Web Filter profiles can enforce web access policy against external feeds that contain hashed URLs or hashed TLS SNI values instead of plaintext URLs. A system external resource of type *category* can be marked as a hash database, assigned a category number, and referenced from a Web Filter profile filter with a Block, Monitor, Warning, or Authenticate action. A single feed can hold up to 25,000,000 entries on high-end models.

This lets organizations that receive web-filtering block lists only in hashed form (ISPs, regulators, and large enterprises acting on regulator-supplied lists) enforce those lists directly, without FortiGate ever receiving or storing the plaintext URLs, and at a scale that matches carrier-grade deployments.

### How it works

**1.** An external resource of type *category* is configured with *Feed content format* = *Hash database* (`set` `threat-feed-hash-mode hash-db`) and pointed at a file of hashed URLs or hashed SNIs. **2.** FortiGate downloads the file over HTTP or HTTPS on the configured refresh interval and loads it into memory as a hash database, assigned to the category number configured on the resource. **3.** The category is listed under *Remote Categories* in the Web Filter profile and given an action: Block, Monitor, Warning, or Authenticate. **4.** At inspection time:

- For HTTP traffic, the requested URL is hashed and matched against the database.

- For HTTPS traffic, the SNI is hashed and matched against the database. **5.** Both proxy-based and flow-based inspection modes are supported.

MD5, SHA-1, and SHA-256 hashes are all supported, and a single feed may mix algorithms.

To make 25M-entry feeds practical, high-end platforms can download feed files up to 2 GB (raised from 128 MB). The 2 GB ceiling applies when the HTTP server advertises an `ETag` in its response header. The downloaded hash file is stored gzip-compressed on disk to conserve space.

### CLI syntax

```
config system external-resource
    edit <name>
        set category <integer>
        set threat-feed-hash-mode { hash-db | plain-text-db }
        set resource <resource-uri>
        set refresh-rate <integer>
    next
end
```

| **Parameter** | **Description** | **Values / Default** |
|---|---|---|
| `edit <name>` | Name of the external resource. This name is displayed as the remote category name in the Web Filter profile. | String |
| **Parameter** | **Description** | **Values / Default** |
| `set category` | Category number assigned to the entries in this feed. Referenced by the Web Filter profile filter and reported in logs and replacement messages. | Integer (remote category range) |
| `set threat-feed-` `hash-mode` | Treats the feed contents as a hash database rather than a plain- text list. Required for hashed URL / SNI enforcement. | `hash-db` \| `plain-` `text-db` (default) |
| `set resource` | HTTP or HTTPS URL of the feed file. | URL string |
| `set refresh-rate` | How often FortiGate re-downloads the feed, in minutes. Set in the GUI as Refresh rate. | 1 – 43200 |

<!-- page 5341 -->

### GUI configuration

The hash database option is exposed on the External Connector page.

**1.** Go to *Security Fabric > External Connectors* and create or edit a *FortiGuard Category* connector. **2.** Set *Update method* to *External feed*. **3.** Set *Feed content format* to *Hash database*. **4.** Enter the *URL of external resource* pointing at the hashed feed file. **5.** Set the *Refresh rate* in minutes.

**6.** Click *OK*. After the feed loads, the *Entry Count* panel on the right shows the number of valid entries. The screenshot below shows a feed with the full 25,000,000 entries loaded. The resource then appears under *Remote Categories* when editing a Web Filter profile at *Security Profiles >* *Web Filter*, where an action can be assigned to it.

<!-- page 5342 -->

### Example 1: Blocking web access using externally supplied hashed URL and SNI lists

A regulator supplies two block lists in hashed form: a list of hashed URLs and a list of hashed SNI values. Neither list contains plaintext URLs. FortiGate retrieves both lists as external resources, assigns each one a category, and blocks matching web traffic in a proxy-based Web Filter profile.

HTTP requests are matched on the hashed URL; HTTPS requests are matched on the hashed SNI. In this walkthrough:

- `CAT_192_HASH_URL_MD5_ONLY` — hashed URL list (`url_hash_md5.txt`), category **192**, action **Block**

- `CAT_199_HASH_SNI_MIXED` — hashed SNI list, mixed algorithms (`sni_hash_mixed.txt`), category **199**, action **Block**

### Topology

FortiGate downloads the hashed URL and hashed SNI feeds, then matches requested URLs (HTTP) and SNI values (HTTPS) against them locally.

The client generates HTTP and HTTPS traffic that is inspected by FortiGate using a Web Filter profile. FortiGate retrieves the hashed URL and hashed SNI lists from an external resource server over HTTP or HTTPS and enforces the configured action on matching traffic.

### Prerequisites

- FortiOS 8.0.1 or later.

- A reachable HTTP or HTTPS server hosting the hashed feed files.

- A firewall policy applying the Web Filter profile to client traffic.

- SSL/SSH inspection is not required for SNI matching, since the SNI is visible in the TLS handshake.

### GUI configuration

**Step 1: Create the hashed URL external resource**

**1.** Go to *Security Fabric > External Connectors* and create a *FortiGuard Category* connector. **2.** Set *Name* to *CAT_192_HASH_URL_MD5_ONLY*. **3.** Set *Update method* to *External feed* and *Feed content format* to *Hash database*. **4.** Set *URL of external resource* to the hashed URL file, for example *http://<server>/external-resources/wf-* *hash-tests/url_hash_md5.txt*. **5.** Set *Refresh rate* to *5* minutes.

<!-- page 5343 -->

**6.** Click *OK*.

**Step 2: Create the hashed SNI external resource**

Repeat Step 1 with *Name* set to *CAT_199_HASH_SNI_MIXED* and the hashed SNI file, for example *http://<server>/external-resources/wf-hash-tests/sni_hash_mixed.txt*.

**Step 3: Block both categories in a Web Filter profile**

**1.** Go to *Security Profiles > Web Filter* and create a profile named *WF_EXTERNAL_HASH*. **2.** Set *Feature set* to *Proxy-based*.

<!-- page 5344 -->

**3.** Enable *FortiGuard Category Based Filter*. **4.** Under *Remote Categories*, select *CAT_192_HASH_URL_MD5_ONLY* and set the action to *Block*. **5.** Select *CAT_199_HASH_SNI_MIXED* and set the action to *Block*.

**6.** Click *OK*, then apply the profile to the firewall policy governing client traffic.

**Step 4: Apply the Web Filter profile to a firewall policy**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create new*. **2.** Set *Name* to *WF*. **3.** Set *Incoming Interface* to the client-side interface (port1) and *Outgoing Interface* to the internet-facing interface (port9). **4.** Set *Source* and *Destination* to *all*, *Schedule* to *always*, and *Service* to *ALL*. **5.** Set *Action* to *ACCEPT* and enable *NAT*. **6.** Set *Inspection Mode* to *Proxy-based*. This is required because WF_EXTERNAL_HASH is a proxy-based profile. **7.** Under *Security Profiles*, enable *Web Filter* and select *WF_EXTERNAL_HASH*. **8.** Set *Protocol Options* to *default* and *SSL Inspection* to *deep-inspection* profile. **9.** Under *Logging Options*, enable *Log Allowed Traffic > All Sessions* so both blocked and passed requests appear in the Security Events log. **10.** Click *OK*.

### CLI configuration

```
config system external-resource
    edit "CAT_192_HASH_URL_MD5_ONLY"
        set category 192
        set threat-feed-hash-mode hash-db
        set resource "http://<server>/external-resources/wf-hash-tests/url_hash_md5.txt"
        set refresh-rate 5
    next
    edit "CAT_199_HASH_SNI_MIXED"
        set category 199
        set threat-feed-hash-mode hash-db
        set resource "http://<server>/external-resources/wf-hash-tests/sni_hash_mixed.txt"
        set refresh-rate 5
    next
end
config webfilter profile
    edit "WF_EXTERNAL_HASH"
        set comment "Hashed url test"
        set feature-set proxy
        config ftgd-wf
            set options error-allow
            config filters
                edit 1
                    set category 192
                    set action block
                next
                edit 2
                    set category 199
                    set action block
                next
            end
        end
    next
end
config firewall policy
    edit 1
        set name "WF"
        set srcintf "port1"
        set dstintf "port9"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set webfilter-profile "WF_EXTERNAL_HASH"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 5346 -->
### Results / output

**HTTP: hashed URL match (category 192)**

From the client, browse to a URL whose MD5 hash is present in `url_hash_md5.txt`, in this case `https://www.example.com`. FortiGate matches the hashed URL, assigns category 192, and returns the block replacement message.

**HTTPS: hashed SNI match (category 199)**

Browse to a site whose SNI hash is present in `sni_hash_mixed.txt`, in this case `https://kernel.org`. FortiGate matches the hashed SNI, assigns category 199, and returns the block replacement message.

<!-- page 5347 -->

**Web Filter logs**

Both requests are logged under *Log & Report > Security Events* with action *Blocked* and the correct remote category.

Corresponding raw log entries:

<!-- page 5348 -->

```
date=2026-08-07 time=11:47:31 eventtime=1786128450767335944 tz="-0700" logid="0316013056"
type="utm" subtype="webfilter"
eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1 policytype="policy" sessionid=32448
srcip=10.1.100.252 srcport=57162 srcintf="port1" dstip=104.20.23.154 dstport=443
dstcountry="United States"
dstintf="port9" proto=6 httpmethod="GET" service="HTTPS" hostname="www.example.com"
profile="WF_EXTERNAL_HASH" action="blocked" reqtype="direct" url="https://www.example.com/"
sentbyte=2539
rcvdbyte=5956 direction="outgoing" msg="URL belongs to a denied category in policy" cat=192
catdesc="192(CAT_192_HASH_URL_MD5_ONLY,...)" ratemethod="domain"
date=2026-08-07 time=11:49:32 eventtime=1786128572015815667 tz="-0700" logid="0316013056"
type="utm" subtype="webfilter"
eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1 policytype="policy" sessionid=32844
srcip=10.1.100.252 srcport=57237 srcintf="port1" dstip=172.105.4.254 dstport=443
dstcountry="Canada"
dstintf="port9" proto=6 httpmethod="GET" service="HTTPS" hostname="kernel.org"
profile="WF_EXTERNAL_HASH" action="blocked" reqtype="direct" url="https://kernel.org/"
sentbyte=2391
rcvdbyte=3942 direction="outgoing" msg="URL belongs to a denied category in policy" cat=199
catdesc="199(CAT_199_HASH_SNI_MIXED,...)" ratemethod="domain"
```

### Troubleshooting and debugging

### Verify that a feed loaded completely

Use `diagnose sys external-resource stats <resource-name>` to confirm how many lines were parsed and whether any were rejected. The output below is from a 25M-entry hashed URL feed:

```
# diagnose sys external-resource stats CAT_206_URL_HASH_MD5_25M
name: CAT_206_URL_HASH_MD5_25M; uuid_idx: 6012; type: category; update_method: feed; total lines:
25000000; valid lines: 25000000; error lines: 0; used: yes; orig max file sz: 134217728; hash-db
max file sz: 2146435072;
```

| **Field** | **Meaning** |
|---|---|
| `total lines` | Lines read from the downloaded feed file. |
| `valid lines` | Lines accepted into the hash database. Should equal `total lines`. |
| `error lines` | Lines rejected as malformed. Non-zero indicates formatting problems in the feed. |
| `used` | Whether the resource is currently referenced by a profile. |
| `orig max file sz` | Maximum file size for a plain-text resource (128 MB). |
| `hash-db max file sz` | Maximum file size for a hash database resource (approximately 2 GB). |

<!-- page 5349 -->

### Scope and limitations

- Maximum supported entries per external resource: **25,000,000**.

- The 25M scale is supported on **high-end models**. Lower-end platforms remain subject to their own memory and file-size limits.

- Maximum feed file size is **2 GB** when the HTTP server advertises an `ETag` header in its response; otherwise the smaller 128 MB limit applies.

- The initial download and load of a 25M-entry list is **not instantaneous** and can take **up to 30 minutes**.

- Supported hash algorithms: **MD5, SHA-1, SHA-256**. A single feed may mix algorithms.

- HTTPS matching is performed on the **SNI**, not on the full URL.
