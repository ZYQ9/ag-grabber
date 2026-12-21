---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Security Profiles"
title: "AI protection"
pages: [2171, 2188]
---

# AI protection

<!-- page 2171 -->

Artificial Intelligence (AI) is rapidly transforming business operations, cybersecurity, and digital infrastructure. Among its most prominent forms are Large Language Models (LLMs), such as GPT, which are a type of Generative AI (GenAI) widely used in chatbot applications, such as ChatGPT, DeepSeek, and others. As these chatbots become more common in corporate environments, new risks emerge. AI applications, including but not limited to chatbots, can inadvertently expose sensitive data. For instance, an employee might paste a confidential email into a chatbot to generate a customized reply, potentially exposing sensitive information.

Securing GenAI has become critical in this evolving landscape. FortiGate offers several methods to restrict or block access to GenAI tools, helping prevent data leaks and protect company information.

The following table outlines the techniques and highlights scenarios where each method may be most effective.

<!-- page 2172 -->

| **Technique** | **Description** |
|---|---|
| Web filter | Using a web filter profile with the FortiGuard Artificial Intelligence Technology category enables users to monitor and block access to sites in this category by matching the requested URL against FortiGuard’s classification. See Protecting GenAI access using web filter on page 2172 for more information. |
| Application control | Using an application control profile with the Generative AI category enables users to monitor and block access to sites in this category by matching traffic patterns against FortiGuard’s Generative AI signatures. This approach goes beyond URL matching by employing deep packet inspection to identify and control application-level traffic, offering enhanced visibility and insight into AI-related activities. See Protecting GenAI access using application control on page 2175 for more information. |
| Data Loss Prevention (DLP) | Using a DLP profile, administrators can block access to LLM applications when specific keywords are detected in user prompts. This technique uses keyword matching and FQDN filtering to prevent sensitive or restricted data from being sent to external AI services. This is particularly useful for enforcing compliance and protecting intellectual property. See Protecting GenAI Access using DLP on page 2180 for more information. |

## Protecting GenAI access using web filter

By leveraging FortiGuard's Artificial Intelligence Technology category within a web filter profile, organizations can proactively restrict access to sites offering AI-related solutions, insights, and resources. This capability is particularly valuable for enterprises aiming to mitigate risks associated with unauthorized AI tool usage.

To confirm that the URL of the LLM application that you need to block is in the Artificial Intelligence Technology category, the URL category can be verified using the FortiGuard Web Filter Lookup.

The `Artificial intelligence technology` FortiGuard category has been added as category `100` in the CLI.

This topic includes examples that incorporate several web filter use cases:

- Example 1: block access to Artificial Intelligence Technology category on page 2172

### Example 1: block access to Artificial Intelligence Technology category

In this example, access to all websites classified under the Artificial Intelligence Technology category is blocked using a web filter profile

<!-- page 2173 -->

**To configure a web filter profile to block the AI category in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*. **2.** Enter a name for the web filter profile. **3.** Choose *Flow-based* or *Proxy-based* feature set based on your preference. Both modes support the *Artificial Intelligence Technology* category. **4.** In the category table, locate the *General Interest - Business* section. Select the *Artificial Intelligence* *Technology*, and set the *Action* to *Block*.

**5.** Configure the remaining settings as needed. **6.** Click *OK*.

**To configure a web filter profile to block the AI category in the CLI:**

```
config webfilter profile
    edit "webfilter"
        set feature-set proxy
        config ftgd-wf
            unset options
            config filters
                edit 100
                    set category 100
                    set action block
                next
            end
        end
        set log-all-url enable
    next
end
```

<!-- page 2174 -->
**To verify that the categories are blocked:**

**1.** Apply the web filter profile in a firewall policy. **2.** On a device that is connected through the FortiGate and uses the policy, visit the following test URL for the category:

```
https://wfurltest.fortiguard.com/wftest/100.html
```

The browser displays a replacement message that the URL is blocked based on the FortiGuard category. Artificial intelligence technology:

When you use certificate-inspection for your SSL inspection profile on the firewall policy, you may not get a blocked page because the FortiGate only looks at the HTTP header and SNI of the certificate. Since the SNI contains the domain wfurltest.fortiguard.com only, this page is rated Information Technology and is not blocked. Use a deep-inspection profile and disable Fortinet from Exempt from SSL Inspection in order to rate the entire URL as Artificial Intelligence Technology.

**To verify the web filter logs:**

**1.** In the GUI, go to *Log & Report > Security Events* and click *Web Filter*. **2.** In the CLI, enter the following:

```
# execute log filter category utm-webfilter
# execute log display
2: date=2023-07-12 time=10:39:13 eventtime=1689183553021358734 tz="-0700" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1
poluuid="996b0a68-2055-51ee-b841-2b3f373c9b37" policytype="policy" sessionid=3255
srcip=10.1.100.31 srcport=35102 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="124f368a-2055-51ee-c7d6-857ab36dd6cb" dstip=154.52.5.202 dstport=443
dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="124f368a-2055-
51ee-c7d6-857ab36dd6cb" proto=6 httpmethod="GET" service="HTTPS"
hostname="wfurltest.fortiguard.com" agent="curl/7.68.0" profile="webfilter" action="blocked"
reqtype="direct" url="https://wfurltest.fortiguard.com/wftest/100.html" sentbyte=849
rcvdbyte=3633 direction="outgoing" msg="URL belongs to a denied category in policy"
ratemethod="domain" cat=100 catdesc="Artificial Intelligence Technology"
```

<!-- page 2175 -->
## Protecting GenAI access using application control

By leveraging FortiGuard’s GenAI application category within security profiles, organizations can monitor and manage AI-related activities, such as ChatGPT usage, ensuring compliance and reducing risk.

This technique offers visibility and insight to AI-related activities with deep packet inspection enabled. Following is a table of log fields available in the CLI and GUI for generative AI monitoring:

| **CLI log field** | **GUI log field** |
|---|---|
| `aiuser` | AI User |
| `model` | Model |
| `dcgeo` | Data Center's Geographical Location |
| `usecase` | Use Case |
| `prompt` | Prompt |
| `cloudgenai` | Generate AI Application |

The following FortiView widgets are available to support real-time monitoring of AI traffic:

- *AI Applications*: Displays top traffic sessions aggregated by AI application, including details such as Risk, AI model, Sessions, and more. Selecting Drill Down on an application reveals specific insights like Users, Use Cases, and Data Center Locations.

- *AI Use Cases*: Categorizes AI activity based on business or operational context, showing top traffic sessions by use case along with related Application, Sessions, and other metrics. Drill Down provides further details such as Users, Applications, and Data Center Locations.

<!-- page 2176 -->

These widgets provide security teams with actionable insights and help enforce governance over AI usage within the network.

**To add the FortiView AI widgets to the Dashboard:**

**1.** Go to *Dashboard > Status*. **2.** Click *Add Widget*.

**3.** Select *FortiView AI Applications*.

**4.** Configure the widget. **5.** Click *OK*. The widget will be added to the *Dashboard*. **6.** Repeat the configuration steps for *FortiView AI Use Cases*.

<!-- page 2177 -->

**7.** Click *OK*. The widget will be added to the *Dashboard*. **8.** Click *Close*.

**To review the generative AI database:**

```
# diagnose autoupdate versions | grep -A 6 GenAI
GenAI Application Definitions
---------
Version: 33.00033 signed
Contract Expiry Date: Thu Jan
                               3 2030
Last Updated using scheduled update on Tue Jun 24 20:59:43 2025
Last Update Attempt: Tue Jun 24 23:10:03 2025
Result: No Updates
```

If you see `Version: 0.00000`, this implies that the AIAP database is not updated yet. For AIAP database to be updated, ensure that at least one firewall policy is utilizing an application control profile. Database updates require FMWR contract.

The `GenAI` application category has been added as `category 36` in the CLI.

### Limitations and advanced configurations

Keep the following limitations and advanced configurations in mind when using Generative AI application control:

- To work with proxy policies while using explicit proxy, for example, inline IPS must be disabled:

```
config ips settings
    set proxy-inline-ips disable
end
```

- Some signatures require deep inspection and some do not. To identify which signatures require deep inspection: **a.** Go to *Security Profiles > Application Signatures*, and locate the *Generative AI* signature. **b.** Hover over the signature to display the popup.

<!-- page 2178 -->

**c.** Locate the *Requirements* field to see whether *SSL Deep Inspection* is required.

- Extended UTM log should be enabled to capture extra information in the log, such as model, message, GenAI user, DC location, and so on. This requires deep inspection.

**To enable extended UTM log for an application list:**

```
config application list
    edit "GenAI"
        set extended-log enable
    next
end
```

This topic includes examples that incorporate several application control use cases:

- Example 1: monitor access to Generative AI category on page 2178

### Example 1: monitor access to Generative AI category

In this example, access to all signatures classified under the Generative AI category are monitored using an application control profile.

**To create an application control sensor to monitor generative AI in the GUI:**

**1.** Monitor generative AI in an application control sensor: **a.** Go to *Security Profiles > Application Control*. **b.** Click *Create New*. **c.** Enter a *Name*. **d.** Set the *Generative AI* category to *Monitor*.

<!-- page 2179 -->

**e.** Configure other fields, as needed. **f.** Click *OK*. **2.** Apply the sensor to a firewall policy with deep inspection: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** In the *Security Profiles* section, enable *Application control* and select the profile that you previously created. In this example, the GenAI profile is selected. **c.** Set *SSL Inspection* to a profile where deep-inspection is enabled. In this example *new-deep-inspection* is selected. **d.** Configure the other settings as needed. **e.** Click *OK*. **3.** On a Client Windows PC, log in to www.chatgpt.com and enter a test prompt. **4.** Review the application control UTM log for OpenAI.ChatGPT_Post: Logs are listed in *Log & Report > Security Events*.

**To implement generative AI application control in the CLI:**

**1.** Monitor generative AI in an application control sensor:

```
config application list
    edit "GenAI"
        config entries
            edit 1
                set category 36
                set action pass
            next
        end
    next
end
```

<!-- page 2180 -->
**2.** Apply the sensor to a firewall policy with deep inspection:

```
config firewall policy
    edit 1
        set name "1"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set ssl-ssh-profile "new-deep-inspection"
        set application-list "GenAI"
        set nat enable
    next
end
```

**3.** On a Client Windows PC, log into www.chatgpt.com and enter a test prompt. **4.** Review the application control UTM log for OpenAI.ChatGPT_Post:

```
# execute log display
1: date=2025-06-25 time=00:13:07 eventtime=1750810387445006017 logid="1059028704" type="utm"
subtype="app-ctrl" eventtype="signature" level="information" vd="vd1" appid=53323
srcip=10.1.100.126 srccountry="Reserved" dstip=110.18.32.47 dstcountry="United States"
srcport=59001 dstport=443 srcintf="port2" srcintfrole="undefined" dstintf="port1"
dstintfrole="undefined" proto=6 service="HTTPS" direction="incoming" policyid=1
policytype="policy" sessionid=1299 applist="GenAI" action="pass" appcat="GenAI"
app="OpenAI.ChatGPT_Post" hostname="110.18.32.47" incidentserialno=61866712 url="/"
httpmethod="POST" msg="GenAI: OpenAI.ChatGPT_Post" usecase="Conversational_Assistant"
aiuser="fftntt@gmail.com" model="auto" dcgeo="US" prompt="generate test log for appctrl"
cloudgenai="APP=OpenAI.ChatGPT, DCGEO=US, UseCase=Conversational_Assistant,
User=fftntt@gmail.com, UserOrganization=org-F2ZasxjlplRvKPgeVfbXbPeM, HistoryTraining=true,
Model=auto, Title='AppCtrl Test Log', Prompt='generate test log for appctrl'" apprisk="low"
```

## Protecting GenAI Access using DLP

The FortiGate Data Loss Prevention (DLP) system helps safeguard your network by inspecting traffic for sensitive data patterns. It scans both inbound and outbound traffic, and based on predefined rules, it can block, log, allow, or quarantine data that matches these patterns.

To prevent the upload of sensitive information to Large Language Model (LLM) applications over HTTPS, FortiGate can block traffic containing specific keywords using the predefined "keyword" data type in the DLP dictionary.

<!-- page 2181 -->

Since web-based chatbot implementations are highly dynamic and can vary significantly, it is recommended to configure both message-based and file-based DLP rules to improve detection accuracy. While this approach enhances protection, it may not be completely foolproof.

For stronger security, it is advisable to restrict access to LLM applications entirely. This can be achieved by:

- Applying a web filter profile with the FortiGuard Artificial Intelligence Technology category set to block, or

- Using an application control profile with the Generative AI category

This topic includes examples that incorporate several DLP use cases:

- Example 1: prevent sensitive LLM searches in the browser on page 2181

### Example 1: prevent sensitive LLM searches in the browser

In this example, a user is conducting a search on an LLM application in the Chrome browser on an office computer, using a sensitive keyword that has been configured in the DLP dictionary. The FortiGate intercepts this traffic using deep inspection and prevents the search that contains sensitive keywords because it matches the DLP profile that has been set up on this FortiGate.

When a sensitive keyword is included in HTTPS upload traffic, the request is blocked and a DLP log is generated.

**To block HTTPS upload traffic that includes sensitive keywords in the GUI:**

**1.** Configure the DLP dictionary: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Dictionary* tab, then click *Create New*. **b.** Set *Name* to *llmapps*. **c.** In the *Dictionary Entries* table click *Create New*: **i.** Set *Type* to *keyword*. **ii.** Set *Pattern* to *fortinet*. **iii.** Enable *Case sensitive*. **iv.** Click *OK*. **d.** Repeat step c and set *Pattern* to *source code*. **e.** Click *OK*. **2.** Configure the DLP sensor: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Sensor* tab, then click *Create New*. **b.** Set *Name* to *llmapps*. **c.** In the *Sensor Entries* section, click *Add*. The *Select Entries* pane is displayed. **d.** Select *Managed Locally* from the dropdown menu.

<!-- page 2182 -->

**e.** Select *llmapps* and click *Apply*. **f.** Click *OK*. **3.** Configure the DLP profile: **a.** Go to *Security Profiles > Data Loss Prevention*, select the *Profile* tab, then click *Create New*. **b.** Set *Name* to *llmapps*. **c.** In the *Rules* section, click *Create New*: **i.** Configure the following settings:

| **Name** | llmapps1 |
|---|---|
| **Sensors** | llmapps |
| **Severity** | Critical |
| **Action** | Block |
| **Type** | File |
| **File type** | builtin-patterns |
| **Protocol** | HTTP-POST |

**ii.** Click *OK*. **d.** In the *Rules* section, click *Create New* again: **i.** Configure the following settings:

| **Name** | llmapps2 |
|---|---|
| **Sensors** | llmapps |
| **Severity** | Critical |
| **Action** | Block |
| **Type** | Message |
| **Protocol** | HTTP-POST |

**ii.** Click *OK*. **e.** Click *OK* to save the profile. **f.** Unset the file type option to enable filtering of all file types, including unknown ones:

```
config dlp profile
    edit "llmapps"
        config rule
            edit 1
                unset file-type
            next
        end
    next
end
```

**4.** Configure the firewall address for the LLM application: **a.** Go to *Policy & Objects > Addresses*, select the *Standard* tab, then click *Create New*. **b.** Set the following:

<!-- page 2183 -->

| **Name** | <name> |
|---|---|
| **Type** | FQDN |
| **FQDN** | See FQDN on page 2185 for the FQDN on the specific LLM application. |

**c.** Click *OK*. **5.** Add the firewall address to a group: **a.** Go to *Policy & Objects > Addresses*, select the *Address Group* tab, then click *Create New*. **b.** Set the following:

| **Group name** | llmapps |
|---|---|
| **Members** | ChatGpt, Gemini, DeepSeek |

**6.** Add the DLP profile and the address group to a firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** Set the *Destination* to *llmapps*. **d.** In the *Security Profiles* section: **i.** Enable *Application control* and select the profile that *QUIC* is blocked in. In this example, the *default* profile is selected. **ii.** Enable *DLP Profile* and select *llmapps*. **e.** Set *SSL Inspection* to *deep-inspection*. **f.** Configure the other settings as needed. **g.** Click *OK*.

**To block HTTPS upload traffic that includes sensitive keywords in the CLI:**

**1.** Configure the DLP dictionary:

```
config dlp dictionary
    edit "llmapps"
        config entries
            edit 1
                set type "keyword"
                set pattern "source code"
                set ignore-case enable
            next
            edit 2
                set type "keyword"
                set pattern "fortinet"
                set ignore-case enable
            next
        end
    next
end
```

**2.** Configure the DLP sensor:

<!-- page 2184 -->

```
config dlp sensor
    edit "llmapps"
        config entries
            edit 1
                set dictionary "llmapps"
            next
        end
    next
end
```

**3.** Configure the DLP profile:

```
config dlp profile
    edit "llmapps"
        set feature-set proxy
        config rule
            edit 1
                set name "llmapps1"
                set severity critical
                set proto http-post
                set filter-by sensor
                set sensor "llmapps"
                set action block
            next
            edit 2
                set name "llmapps2"
                set type message
                set proto http-post
                set filter-by sensor
                set sensor "llmapps"
                set action block
            next
        end
    next
end
```

**4.** Configure the firewall address for the LLM application:

```
config firewall address
    edit <name>
        set type fqdn
        set fqdn <string>
    next
end
```

See FQDN on page 2185 for the FQDN on the specific LLM application. **5.** Add the firewall addresses to a group:

```
  config firewall addrgrp
     edit "llmapps"
         set member "ChatGpt" "Gemini" "DeepSeek"
    next
end
```

<!-- page 2185 -->
**6.** Add the DLP profile and the FQDN address to a firewall policy:

```
config firewall policy
    edit 1
        set name "llmapps "
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "llmapps"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set dlp-profile "llmapps"
        set application-list "default"
        set nat enable
    next
end
```

### FQDN

A firewall address should be created for each LLM application:

| **LLM application** | **FQDN** |
|---|---|
| **ChatGPT** | *chat.openai.com* |
| **Gemini** | *gemini.google.com* |
| **DeepSeek** | *chat.deepseek.com* |

### Verification

**ChatGPT:**

**1.** Visit https://chat.openai.com. **2.** Search for any phrase that includes keywords set up in the DLP dictionary.

<!-- page 2186 -->

**3.** Verify that the request failed and an error was generated. **4.** Review the log that was generated when the attempt was made to send an HTTP POST request containing sensitive keywords:

```
1: date=2024-03-15 time=09:59:35 eventtime=1710453575538415503 tz="+1200" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1
rulename="llmapps1" dlpextra="Sensor 'llmapps' matching any: ('llmapps'=1) >= 1; match."
filtertype="sensor" filtercat="file" severity="critical" policyid=1 poluuid="eea32b46-db4e-
51ee-92a9-b46e5580db33" policytype="policy" sessionid=69254 epoch=424445846 eventid=1
srcip=13.13.13.13 srcport=56747 srccountry="United States" srcintf="port2"
srcintfrole="undefined" srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=104.18.37.228
dstport=443 dstcountry="United States" dstintf="port1" dstintfrole="undefined"
```

**Gemini:**

**1.** Visit https://gemini.google.com . **2.** Search for any phrase that includes keywords set up in the DLP dictionary.

<!-- page 2187 -->

**3.** Verify that the request failed and an error was generated. **4.** Review the log that was generated when the attempt was made to send an HTTP POST request containing sensitive keywords:

```
1: date=2024-03-15 time=12:46:08 eventtime=1710463568053453203 tz="+1200" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1
rulename="llmapps1" dlpextra="Sensor 'llmapps' matching any: ('llmapps'=1) >= 1; match."
filtertype="sensor" filtercat="file" severity="critical" policyid=1 poluuid="eea32b46-db4e-
51ee-92a9-b46e5580db33" policytype="policy" sessionid=77832 epoch=424449372 eventid=1
srcip=13.13.13.13 srcport=58137 srccountry="United States" srcintf="port2"
srcintfrole="undefined" srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=142.251.33.110
dstport=443 dstcountry="United States" dstintf="port1" dstintfrole="undefined"
dstuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" proto=6 service="HTTPS" filetype="unknown"
direction="outgoing" action="block" hostname="gemini.google.com"
url="https://gemini.google.com/_
/BardChatUi/data/assistant.lamda.BardFrontendService/StreamGenerate?bl=boq_assistant-bard-web-
server_20240313.09_p0&f.sid=2103257702826212605&hl=en&_reqid=1474614&rt=c" agent="Mozilla/5.0
(Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0
Safari/537.36" httpmethod="POST" referralurl="https://gemini.google.com/"
filename="StreamGenerate" filesize=2211 profile="llmapps"
```

**DeepSeek:**

**1.** Visit https://chat.deepseek.com. **2.** Search for any phrase that includes keywords set up in the DLP dictionary.

**3.** Verify that the request failed and an error was generated. **4.** Review the log that was generated when the attempt was made to send an HTTP POST request containing sensitive keywords:

```
1: date=2025-03-13 time=05:42:35 eventtime=1741797755180776410 tz="+1200" logid="0954024576"
type="utm" subtype="dlp" eventtype="dlp" level="warning" vd="root" ruleid=1
rulename="llmapps1" dlpextra="Sensor 'lmapps' matching any: ('llmapps'=2) >= 1; match."
filtertype="sensor" filtercat="file" severity="critical" policyid=3 poluuid="27681982-ff5c-
51ef-61f2-c3db5a98100c" policytype="policy" sessionid=22163 epoch=1199369450 eventid=1
srcip=10.10.10.13 srcport=65353 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="d2f06fda-15e7-51ee-0d22-faaf5170dad2" dstip=104.18.27.90 dstport=443
dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="bb60c556-ff59-
51ef-216d-86ad81ccf871" proto=6 service="HTTPS" filetype="unknown" direction="outgoing"
action="block" hostname="chat.deepseek.com"
url="https://chat.deepseek.com/api/v0/chat/completion" agent="Mozilla/5.0 (Windows NT 10.0;
Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
httpmethod="POST" referralurl="https://chat.deepseek.com/a/chat/s/fcd6fce1-bdd8-4999-b49f-
c27eacb1f960" filename="completion" filesize=187 profile="llmapps"
```

<!-- page 2188 -->
