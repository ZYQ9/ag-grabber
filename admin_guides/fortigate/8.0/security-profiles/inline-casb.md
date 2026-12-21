---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Security Profiles"
title: "Inline CASB"
pages: [2796, 2827]
---

# Inline CASB

<!-- page 2796 -->

The inline CASB security profile enables the FortiGate to perform granular control over SaaS applications directly on firewall policies. The supported controls include:

| **Control** | **Description** |
|---|---|
| Privilege control | Specify the action to apply to user activities per application such as upload, download, share, delete, log in, and so on. See Privilege control on page 2797 for an example. |
| Safe search | On SaaS applications that support searching, enable and select the level of safe search. See Safe search on page 2800 for an example. |
| Tenant control | Allow only users belonging to specific domains to access the SaaS application. See Tenant control on page 2803 for an example. |
| Advanced tenant control | Allows for much more granular manipulation of HTTP requests, including custom headers and dynamic attribute mapping. See Advanced tenant control on page 2807 for an example. |
| UTM bypass | For each user activity, bypass further UTM scanning any of the following security profiles: • Antivirus • DLP • File filter • Video filter • Web filter See UTM bypass on page 2809 for an example. |

Administrators can customize their own SaaS applications, matching conditions, and custom controls and actions. The CASB-DB is delivered exclusively from the FortiGuard Distribution Server (FDS) for customers that have the license .

<!-- page 2797 -->

A firewall policy must use proxy-based inspection with a deep inspection SSL profile to apply the inline CASB profile and scan the traffic payload.

Inline CASB can be applied to a firewall policy or a proxy policy.

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 133 for more information.

The Inline-CASB Application Definitions entitlement is licensed under the basic firmware and updates contract. To view the entitlement information, go to *System > FortiGuard* and expand the *Firmware,* *VM, and base subscriptions* section in the *Subscriptions > Licensed* tab.

**To enable inline CASB security profiles in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** Search for and enable *Inline-CASB*. **3.** Click *Apply*.

See Inline CASB examples on page 2797 for sample configurations.

## Inline CASB examples

The following examples are included:

- Privilege control on page 2797

- Safe search on page 2800

- Tenant control on page 2803

- Advanced tenant control on page 2807

- UTM bypass on page 2809

- Customized SaaS application and user activity on page 2813

- SaaS application risk visibility on page 2817

- Restricting ChatGPT and Claude to corporate tenants with inline CASB on page 2819

### Privilege control

In this example, logging in to Microsoft Outlook is blocked by the privilege control settings in the inline CASB profile.

**To configure an inline CASB profile with privilege control in the GUI:**

**1.** Configure the inline CASB profile: **a.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **b.** Enter a *Name*, such as *outlook_test*. **c.** In the *SaaS Applications* table, click *Create new*. The *Create SaaS Application Rules* pane opens. **d.** Search *Outlook* and select the *Microsoft* application, then click *Next*.

<!-- page 2798 -->

**e.** In the *Privilege Control* table, select *login* and from the *Set Action* dropdown, select *Block*.

**f.** Click *OK* to save the rule. **g.** Click *OK* to save the CASB Profile. **2.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. Edit an existing policy, or create a new one. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *Inline-CASB* and select the *outlook_test* profile. **d.** Set the *SSL Inspection* profile to one that uses deep inspection. **e.** Configure the other settings as needed. **f.** Click *OK*.

<!-- page 2799 -->

**To configure an inline CASB profile with privilege control in the CLI:**

**1.** Configure the inline CASB profile:

```
config casb profile
    edit "outlook_test"
        config saas-application
            edit "microsoft"
                config access-rule
                    edit "microsoft-login"
                        set action block
                    next
                end
            next
        end
    next
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 6
        set name "casb_test"
        set srcintf "port1"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "ssl"
        set casb-profile "outlook_test"
        set nat enable
    next
end
```

**To test the configuration:**

**1.** Open a browser and attempt to access the Outlook login page. **2.** The traffic is blocked by the firewall policy. The browser displays a replacement message: *Blocked by Inline* *CASB Control*.

<!-- page 2800 -->

**Sample log:**

```
1: date=2026-04-07 time=17:07:45 eventtime=1775606865001260027 tz="-0700" logid="2500010000"
type="utm" subtype="casb" eventtype="casb" level="warning" vd="root" policyid=6 poluuid="23fa6e58-
fd3a-51f0-fcba-755a1c0b5610" sessionid=440036 srcip=13.13.13.13 dstip=40.126.24.83 srcport=45698
dstport=443 srcintf="port1" srcintfrole="undefined" srcuuid="1c9e034e-72bc-51f0-4866-42e7eacff7bb"
dstintf="port3" dstintfrole="undefined" dstuuid="70b43f6e-1e2b-51f1-c748-c3c24466ed2e" proto=6
url="https://login.microsoftonline.com/favicon.ico" action="block" profile="outlook_test"
saasapp="microsoft" useractivity="microsoft-login" subaction="monitor" tenantmatch="missed"
activitycategory="activity-control" msg="CASB access was blocked because it contained banned
activity."
```

### Safe search

In this example, safe search is configured for Google in the inline CASB profile.

**To configure an inline CASB profile with safe search in the GUI:**

**1.** Configure the inline CASB profile: **a.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **b.** Enter a *Name*, such as *google_test*. **c.** In the *SaaS Applications* table, click *Create new*. The *Create SaaS Application Rules* pane opens. **d.** Search *google* and select the *google* application, then click *Next*.

<!-- page 2801 -->

**e.** Enable *Safe search*.

<!-- page 2802 -->

**f.** Click *OK* to save the rule. **g.** Click *OK* to save the CASB Profile. **2.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. Edit an existing policy, or create a new one. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *Inline-CASB* and select the *google_test* profile. **d.** Set the *SSL Inspection* profile to one that uses deep inspection. **e.** Configure the other settings as needed. **f.** Click *OK*.

**To configure an inline CASB profile with safe search in the CLI:**

**1.** Configure the inline CASB profile:

```
config casb profile
    edit "google_test"
        config saas-application
            edit "google"
                set safe-search enable
                set safe-search-control "strict"
            next
        end
    next
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 7
        set name "casb_test_google"
        set srcintf "port1"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "ssl"
        set casb-profile "google_test"
        set nat enable
    next
end
```

**To test the configuration:**

**1.** Open a browser and attempt to search in Google for content that is considered mature or explicit. **2.** The sensitive content is filtered out in the search results.

<!-- page 2803 -->

**Sample log:**

```
1: date=2026-04-08 time=09:01:46 eventtime=1775664106064977832 tz="-0700" logid="2500010002"
type="utm" subtype="casb" eventtype="casb" level="information" vd="root" policyid=7
poluuid="23fa6e58-fd3a-51f0-fcba-755a1c0b5610" sessionid=482175 srcip=13.13.13.13
dstip=142.251.154.119 srcport=60126 dstport=443 srcintf="port1" srcintfrole="undefined"
srcuuid="1c9e034e-72bc-51f0-4866-42e7eacff7bb" dstintf="port3" dstintfrole="undefined"
dstuuid="70b43f6e-1e2b-51f1-c748-c3c24466ed2e" proto=6
url="https://www.google.com/complete/search?q=explicit.com&safe=active" action="monitor"
profile="google_test" saasapp="google" useractivity="google-safe-search" operation="strict"
subaction="monitor" tenantmatch="missed" activitycategory="safe-search-control" msg="CASB access
was monitored because it contained activity."
```

### Tenant control

In this example, tenant control is configured for Microsoft in the inline CASB profile for the fortinet-us.com domain.

**To configure an inline CASB profile with tenant control in the GUI:**

**1.** Configure the inline CASB profile: **a.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **b.** Enter a *Name*, such as *microsoft_test*. **c.** In the *SaaS Applications* table, click *Create new*. The *Create SaaS Application Rules* pane opens. **d.** Search *Microsoft* and select the *Microsoft* application, then click *Next*.

<!-- page 2804 -->

**e.** Enable *Tenant control*. Click the *+* and enter *fortinet-us.com*.

<!-- page 2805 -->

**f.** Click *OK* to save the rule. **g.** Click *OK* to save the CASB Profile. **2.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. Edit an existing policy, or create a new one. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *Inline-CASB* and select the *microsoft_test* profile. **d.** Set the *SSL Inspection* profile to one that uses deep inspection. **e.** Configure the other settings as needed. **f.** Click *OK*.

**To configure an inline CASB profile with tenant control in the CLI:**

**1.** Configure the inline CASB profile:

```
config casb profile
    edit "microsoft_test"
        config saas-application
            edit "microsoft"
                set tenant-control enable
                set tenant-control-tenants "fortinet-us.com"
            next
        end
    next
end
```

**2.** Configure the firewall policy:

```
config firewall policy
    edit 8
        set name "casb_test_microsoft"
        set srcintf "port1"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "ssl"
        set casb-profile "microsoft_test"
        set nat enable
    next
end
```

**To test the configuration:**

**1.** Open a browser and attempt to log in to Microsoft Office 365 with a fortinet-us.com account. **2.** Since the domain is valid, the user can log in successfully.

<!-- page 2806 -->

**3.** Attempt to log in to Microsoft Office 365 with another account with a different domain. **4.** The domain is invalid. The user is unable to log in, and an error message appears: *Your network* *administrator has blocked access*.

**Sample log:**

```
  1: date=2026-04-08 time=09:33:27 eventtime=1775666006955935136 tz="-0700" logid="2500010002"
  type="utm" subtype="casb" eventtype="casb" level="information" vd="root" policyid=8
  poluuid="23fa6e58-fd3a-51f0-fcba-755a1c0b5610" sessionid=484445 srcip=13.13.13.13
  dstip=20.190.190.130 srcport=59380 dstport=443 srcintf="port1" srcintfrole="undefined"
  srcuuid="1c9e034e-72bc-51f0-4866-42e7eacff7bb" dstintf="port3" dstintfrole="undefined"
  dstuuid="70b43f6e-1e2b-51f1-c748-c3c24466ed2e" proto=6
  url="https://login.microsoftonline.com/common/login" action="monitor" profile="microsoft_test"
  saasapp="microsoft" useractivity="microsoft-tenant-control" operation="tenant" subaction="monitor"
tenantmatch="missed" activitycategory="tenant-control" msg="CASB access was monitored because it
contained activity."
```

<!-- page 2807 -->
### Advanced tenant control

Advanced tenant control allows administrators to go beyond simple tenant restriction by performing granular manipulation of HTTP headers—including adding, modifying, or deleting request headers. By defining custom SaaS applications and user activities, administrators can inject specific metadata (such as business unit, location, or tenant IDs) into the traffic flow for better visibility or compliance at the destination SaaS application.

**To configure a customized inline CASB profile with advanced tenant control:**

**1.** Configure the CASB SaaS application:

```
config casb saas-application
    edit "httpbin"
        set domains "httpbin.org"
        config input-attributes
            edit "business_name"
            next
            edit "city"
            next
            edit "province"
            next
        end
    next
end
```

**2.** Configure the CASB user activity:

```
config casb user-activity
    edit "httpbin-tenant"
        set application "httpbin"
        set category advanced-tenant-control
        config control-options
            edit "tenant-control"
                config operations
                    edit "add_header1"
                        set action new-on-not-found
                        set header-name "X-Business-Name"
                        set value-from-input enable
                        set value-name-from-input "business_name"
                    next
                    edit "add_header2"
                        set action new-on-not-found
                        set header-name "X-City"
                        set value-from-input enable
                        set value-name-from-input "city"
                    next
                    edit "add_header3"
                        set action new-on-not-found
                        set header-name "X-Province"
                        set value-from-input enable
                        set value-name-from-input "province"
                    next
                end
            next
        end
    next
end
```

<!-- page 2808 -->
**3.** Configure the inline CASB profile:

```
config casb profile
    edit "advanced_casb"
        config saas-application
            edit "httpbin"
                set tenant-control enable
                config advanced-tenant-control
                    edit "httpbin-tenant"
                        config attribute
                            edit "business_name"
                                set input "Pochiya Limited"
                            next
                            edit "city"
                                set input "Coquitlam"
                            next
                            edit "province"
                                set input "BC"
                            next
                        end
                    next
                end
            next
        end
    next
end
```

**4.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set casb-profile "advanced_casb"
        set schedule "always"
        set service "HTTPS"
        set action accept
    next
end
```

<!-- page 2809 -->
### Verification

To verify that the headers are being injected correctly, perform a request from a client behind the FortiGate to the configured domain using `curl`:

```
# curl -k https://httpbin.org/headers
{
  "headers": {
    "Accept": "*/*",
    "Host": "httpbin.org",
    "User-Agent": "curl/7.68.0",
    "X-Business-Name": "Pochiya Limited",
    "X-City": "Coquitlam",
    "X-Province": "BC"
  }
}
```

The successful verification of the custom headers (X-Business-Name, X-City, and X-Province) confirms that the FortiGate is successfully intercepting the HTTPS traffic, identifying the SaaS application context, and performing real-time header manipulation.

### UTM bypass

In this example, UTM bypass is configured for Dropbox file downloading in the inline CASB profile.

**To configure an inline CASB profile with UTM bypass in the GUI:**

**1.** Configure the inline CASB profile: **a.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **b.** Enter a *Name*, such as *dropbox_test*. **c.** In the *SaaS Applications* table, click *Create new*. The *Create SaaS Application Rules* pane opens. **d.** Search *dropbox* and select the *dropbox* application, then click *Next*.

<!-- page 2810 -->

**e.** In the *Privilege Control* table, select *download-file* and from the *Set Action* dropdown, select *Bypass*.

The *Bypass UTM Profile(s)* pane opens. **f.** Click the *+* and set *Profile(s)* to *File Filter*.

<!-- page 2811 -->

**g.** Click *OK* to save the bypass UTM profile. **h.** Click *OK* to save the inline CASB rule. **i.** Click *OK* to save the inline CASB profile **2.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. Edit an existing policy, or create a new one. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *Inline-CASB* and select the *dropbox_test* profile. **d.** Set the *SSL Inspection* profile to one that uses deep inspection. **e.** Configure the other settings as needed. **f.** Click *OK*.

**To configure an inline CASB profile with UTM bypass in the CLI:**

**1.** Configure the inline CASB profile:

```
config casb profile
    edit "dropbox_test"
        config saas-application
            edit "dropbox"
                config access-rule
                    edit "dropbox-download-file"
                        set bypass file-filter
                        set action bypass
                    next
                end
            next
        end
    next
end
```

<!-- page 2812 -->
**2.** Configure the firewall policy:

```
config firewall policy
    edit 9
        set name "casb_test_dropbox"
        set srcintf "port1"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "ssl"
        set casb-profile "dropbox_test"
        set nat enable
    next
end
```

**To test the configuration:**

**1.** Open a browser and log in to Dropbox. **2.** Attempt to download a file, such as a PDF. The download is successful.

**Sample log:**

```
1: date=2026-04-08 time=10:55:23 eventtime=1775670922625406688 tz="-0700" logid="2500010001"
type="utm" subtype="casb" eventtype="casb" level="information" vd="root" policyid=9
poluuid="23fa6e58-fd3a-51f0-fcba-755a1c0b5610" policytype="policy" sessionid=3574
srcip=13.13.13.13 dstip=162.125.1.15 srcport=48562 dstport=443 srcintf="port1"
srcintfrole="undefined" srcuuid="1c9e034e-72bc-51f0-4866-42e7eacff7bb" dstintf="port3"
dstintfrole="undefined" dstuuid="70b43f6e-1e2b-51f1-c748-c3c24466ed2e" proto=6
url="https://uc3b405d6c8b72a0ba53075676f1.dl.dropboxusercontent.com/cd/0/get/C-OZIEfbqTRl_N_
lx1yMpq31pEBeubCP_
e1nsVnQuBjiDcU3LpfKGJqbl5jTpifx0NaSr271UwNjqW5ZE07rMKT3vLFWPKwBzw7hfhrRjW2MshlVg2g3qd85EtvXKCAiTXB
FiMPVci6LmjDfAnARaz2EU9qizzw0JahHTPANAiOeoQ/file?_download_
id=399831976025986201628746329668162684155635121667676120608087983697&_log_download_success=1"
action="bypass" profile="dropbox_test" saasapp="dropbox" useractivity="dropbox-download"
subaction="monitor" tenantmatch="missed" activitycategory="activity-control" msg="CASB access was
allowed although it contained activity."
```

<!-- page 2813 -->
### Customized SaaS application and user activity

In this example, a custom SaaS application is created (pc4) with a custom user action. When a user accesses pc4.qa.fortinet.com/virus, they are redirected to pc4.qa.fortinet.com/testweb/testweb.htm.

**To configure a customized inline CASB profile in the GUI:**

**1.** Configure the inline CASB profile: **a.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **b.** Enter a *Name*, such as *custom_test*. **c.** In the *SaaS Applications* table, click *Create new*. The *Create SaaS Application Rules* pane opens. **d.** Click *Create new* to create a custom entry. The *Create Inline-CASB SaaS Application* pane opens. **e.** Enter the *Name* (*pc4*) and *Domains* (*pc4.qa.fortinet.com*), then click *OK*.

**f.** Search *pc4* and select *pc4*, then click *Next*. **g.** Configure the custom control and action: **i.** In the *Custom Controls* table, *Create new*. The *Create Custom Control* pane opens. **ii.** Enter a *Name*, such as *pc4-virus_test_replace*. **iii.** Set *Apply when HTTP packet matches* to *All of the following*. **iv.** Enable *URL path* and enter */virus*.

<!-- page 2814 -->

**v.** In the *Application-Defined Controls* table, *Create new*. The *Create Custom Control Action* pane opens. **vi.** Enter a *Name*, such as *virus_replace_operation*. **vii.** Set the *Control Type* to *Edit URL path*. **viii.** Set the *Action* to *Replace path with value*. **ix.** Set the *Path* to */virus*. **x.** Set the *Value* to */testweb/testweb.html*.

<!-- page 2815 -->

**xi.** Click *OK* to save the custom action. **xii.** Click *OK* to save the custom control. **h.** Click *OK* to save the application rule. **i.** Click *OK* to save the inline CASB profile. **2.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. Edit an existing policy, or create a new one. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *Inline-CASB* and select the *custom_test* profile. **d.** Set the *SSL Inspection* profile to one that uses deep inspection. **e.** Configure the other settings as needed. **f.** Click *OK*.

**To configure a customized inline CASB profile in the CLI:**

**1.** Configure the CASB SaaS application:

```
config casb saas-application
    edit "pc4"
        set domains "pc4.qa.fortinet.com"
    next
end
```

**2.** Configure the CASB user activity:

<!-- page 2816 -->

```
config casb user-activity
    edit "pc4-virus_test_replace"
        set application "pc4"
        set category other
        config match
            edit 1
                config rules
                    edit 1
                        set type path
                        set match-value "/virus"
                    next
                end
            next
        end
        config control-options
            edit "virus_replace_operation"
                config operations
                    edit "virus_replace_operation"
                        set target path
                        set action replace
                        set search-key "/virus"
                        set values "/testweb/testweb.html"
                    next
                end
            next
        end
    next
end
```

**3.** Configure the inline CASB profile:

```
config casb profile
    edit "custom_test"
        config saas-application
            edit "pc4"
                config custom-control
                    edit "pc4-virus_test_replace"
                        config option
                            edit "virus_replace_operation"
                            next
                        end
                    next
                end
            next
        end
    next
end
```

**4.** Configure the firewall policy:

```
config firewall policy
    edit 10
        set name "casb_test_custom"
        set srcintf "port1"
        set dstintf "port3"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "ssl"
        set casb-profile "custom_test"
        set nat enable
    next
end
```

<!-- page 2817 -->
**To test the configuration:**

**1.** Open a browser and go to pc4.qa.fortinet.com/virus. **2.** Access is redirected to pc4.qa.fortinet.com/testweb/testweb.htm.

**Sample log:**

```
1: date=2023-08-21 time=08:31:06 eventtime=1692631866382806917 tz="-0700" logid="2500010001"
type="utm" subtype="casb" eventtype="casb" level="information" vd="vdom1" msg="CASB access was
allowed although it contained activity." policyid=10 sessionid=3139 srcip=10.1.100.195
dstip=172.16.200.44 srcport=56774 dstport=80 srcintf="port1" srcintfrole="undefined"
dstintf="port3" dstintfrole="undefined" proto=6
url="http://pc4.qa.fortinet.com/testweb/testweb.html" action="bypass" profile="custom_test"
saasapp="pc4" useractivity="pc4-virus_test_replace" activitycategory="other"
```

### SaaS application risk visibility

The *Security Profiles > Inline-CASB* page includes risk level classification and filtering for SaaS applications, enabling administrators to quickly identify and prioritize higher-risk applications using FortiGuard-provided risk ratings.

If you are unable to view Inline-CASB security profiles, go to *System > Feature Visibility* to enable them. Updated definitions for Inline-CASB applications are downloaded from FortiGuard when one or more policies have a security profile with Inline-CASB scanning enabled.

<!-- page 2818 -->

**To use the Risk column:**

**1.** Go to *Security Profiles > Inline-CASB*. **2.** On the *SaaS Application* tab, the *Risk* column visually communicates the risk level for each application based on FortiGuard statistics.

**3.** On the *Risk* column header, click the *Filter* icon to filter the applications by risk level. You can filter the applications by applying a filter to the *Risk* column or by applying a filter to both the *Risk* column and the *Popularity* column.

With the filter(s) applied, administrators can focus on a reduced number of SaaS application entries:

<!-- page 2819 -->

### Restricting ChatGPT and Claude to corporate tenants with inline CASB

This example uses an inline CASB profile to restrict access to generative AI (GenAI) services such as ChatGPT and Claude to approved corporate tenants. After SSL deep inspection decrypts the session, the FortiGate adds a vendor-specific HTTP header to each request that it sends to the GenAI application. The header lists the tenant identifiers that the organization allows, so users can sign in only with accounts that belong to the approved GenAI tenant, and sign-in attempts with any other account fail. This reduces the likelihood that corporate data ends up in unmanaged GenAI accounts, while approved use of the applications continues to work.

The FortiGate identifies Claude and ChatGPT traffic by using the FortiGuard-provided Claude and ChatGPT SaaS application definition, and adds the tenant restriction header through a custom control in the inline CASB profile.

### Prerequisites

- The firewall policy that matches traffic to the GenAI applications uses proxy-based inspection mode.

- The policy uses an SSL/SSH inspection profile with full SSL inspection (deep inspection). Certificate inspection is insufficient, because the FortiGate can only add HTTP headers to decrypted traffic.

- The CA certificate used by the SSL/SSH inspection profile (for example, *Fortinet_CA_SSL* or your own CA) is installed and trusted on the endpoints.

- The FortiGate has a valid FortiGuard entitlement for Inline-CASB application definitions, so that the SaaS application is available.

- You have collected the tenant identifier of each account that users are allowed to access:

- ChatGPT: a workspace ID for each allowed workspace. A workspace ID is available only for ChatGPT Enterprise and ChatGPT Team.

- Claude: an organization ID for each allowed organization or account. All Claude accounts, including personal accounts, have an organization ID.

<!-- page 2820 -->

### Considerations

- A workspace ID exists only for ChatGPT Enterprise and ChatGPT Team workspaces. Free and Plus consumer accounts do not have one, so individual personal ChatGPT accounts cannot be added to the allowed list. When the header is present, ChatGPT rejects every workspace that the header does not list, including personal workspaces.

- All Claude accounts, including personal ones, belong to an organization with its own organization ID. Adding organization IDs to the header content therefore covers Claude Enterprise organizations as well as specific personal accounts.

- If the ChatGPT header content contains a malformed UUID, ChatGPT rejects all requests with HTTP 400 Bad Request. Test the value before rolling the configuration out.

- This configuration only controls traffic that the FortiGate inspects. Traffic that bypasses the FortiGate, for example from unmanaged devices on other networks, is unaffected. Tenant restrictions are enforced on the network, so pair them with identity controls on the vendor side, such as SSO enforcement and domain capture, where the vendor offers them.

- Other GenAI vendors may also support tenant restriction headers. Where a vendor documents one, the same configuration works with that vendor's application and header.

### Configuration workflow

**1.** Collect the tenant identifiers from ChatGPT and Claude. **2.** Create an inline CASB profile with a SaaS application rule and custom control for Claude. **3.** Add a SaaS application rule and custom control for ChatGPT. **4.** Apply the inline CASB profile to the firewall policy. **5.** Verify the configuration.

**To collect the tenant identifiers:**

**1.** For ChatGPT, note the workspace ID (a UUID) of each allowed workspace in the ChatGPT Enterprise admin settings. For details, see Corporate Network Controls in ChatGPT Enterprise. **2.** For Claude, note the organization ID (a UUID) of each allowed organization or account. The ID is shown in *Settings > Account* and at the bottom of *Organization settings > Organization*. For details, see Enforce network-level access control with Tenant Restrictions.

**To configure the inline CASB profile for Claude in the GUI:**

**1.** Go to *Security Profiles > Inline-CASB* and click *Create New*. **2.** Enter a *Name*, such as `GenAI-tenant-restrictions`. **3.** In the *SaaS applications* section, click *Create new*. The *Create SaaS Application Rules* wizard opens. **4.** On the *Select application* step, select *Claude*, then click *Next*. **5.** On the *Choose CASB controls* step, leave the *Privilege control* activities set to *Allow*. **6.** Under *Custom controls*, click *Create new*. The *Create custom control* pane opens with *Application* set to *Claude*. **7.** Configure the custom control: **a.** Enter a *Name*, such as `tenant-restriction`. FortiOS prefixes the application name, so the resulting CLI entry is `claude-tenant-restriction`.

<!-- page 2821 -->

**b.** Leave the *User activity identification* criteria disabled, so that the control applies to all traffic that FortiOS identifies as Claude. **c.** Under *Application-Defined controls*, click *Create new*. The *Create custom control Action* pane opens. **d.** Configure the action:

- *Name*: enter a name, such as `add-anthropic-header`.

- *Control type*: select *Manipulate HTTP headers*.

- *Action*: select *Create header*.

- *Header name*: enter `anthropic-allowed-org-ids`.

- *Header value*: enter the allowed organization UUIDs, separated by commas.

**e.** Click *OK* to save the action. **f.** Click *OK* to save the custom control. The custom control appears under *Custom controls*, with the header action shown in the *Adjustment* column.

<!-- page 2822 -->

**8.** Click *OK* to save the SaaS application rule. Claude is listed under *SaaS applications* with *Status* set to *Enabled*.

<!-- page 2823 -->

**9.** Click *OK* to save the profile.

The FortiGate adds the header to each matching request, for example:

```
anthropic-allowed-org-ids: 8e2d4b19-c6a7-4f35-b1d0-72a9e5c3084f
```

The organization ID above is illustrative and not valid; replace it with your actual organization ID.

Anthropic checks the header and rejects sign-ins from organizations that the allowed list does not include.

Anthropic also supports splitting the allowed list over numbered continuation headers when it does not fit on one header line. See Enforce network-level access control with Tenant Restrictions for the exact syntax.

**To configure the inline CASB profile for Claude in the CLI:**

**1.** Create the custom user activity that adds the header:

```
config casb user-activity
    edit "claude-tenant-restriction"
        set application "claude"
        set category other
        config control-options
            edit "add-anthropic-header"
                config operations
                    edit "add-anthropic-header"
                        set action new
                        set header-name "anthropic-allowed-org-ids"
                        set values "<org_UUID_1>,<org_UUID_2>"
                    next
                end
            next
        end
    next
end
```

<!-- page 2824 -->
**2.** Reference the custom user activity and its control option in the inline CASB profile:

```
config casb profile
    edit "GenAI-tenant-restrictions"
        config saas-application
            edit "claude"
                config custom-control
                    edit "claude-tenant-restriction"
                        config option
                            edit "add-anthropic-header"
                            next
                        end
                    next
                end
            next
        end
    next
end
```

**To add ChatGPT to the inline CASB profile:**

Repeat the Claude procedure for ChatGPT:

**1.** In the `GenAI-tenant-restrictions` profile, create a SaaS application rule and select the ChatGPT application. **2.** Create a custom control with an action that uses *Control type* set to *Manipulate HTTP headers*, *Header* *name* set to `ChatGPT-Allowed-Workspace-Id`, and *Header value* set to the allowed workspace UUIDs, separated by commas without spaces. Set *Action* to *Create header*.

FortiGate adds the header to each request, for example:

```
ChatGPT-Allowed-Workspace-Id: a3c1f7e2-5b94-4d08-9e6a-1c72d8b0f453
```

The workspace ID above is illustrative and not valid; replace it with your actual workspace ID.

When a user signs in to ChatGPT with an account that has no allowed workspace, ChatGPT displays a sign-in error and prompts the user to attempt to sign in again.

**To apply the inline CASB profile to the firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and create or edit the policy that matches traffic from users to the internet. **2.** Set *Inspection mode* to *Proxy-based*.

<!-- page 2825 -->

**3.** Enable *Inline-CASB* and select the `GenAI-tenant-restrictions` profile. **4.** Set *SSL Inspection* to a profile that uses full SSL inspection, such as *deep-inspection*. **5.** Click *OK*.

**To apply the inline CASB profile to the firewall policy in the CLI:**

```
config firewall policy
    edit <id>
        set name "GenAI-tenant-restriction"
        set srcintf "<internal_interface>"
        set dstintf "<wan_interface>"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set ssl-ssh-profile "deep-inspection"
        set casb-profile "GenAI-tenant-restrictions"
        set nat enable
    next
end
```

**To verify the configuration:**

**1.** From a client whose traffic passes through the FortiGate policy, sign in to ChatGPT with a corporate account and confirm that access succeeds. **2.** Sign in to ChatGPT with a personal account and confirm that access fails. ChatGPT displays a sign-in error and prompts the user to attempt to sign in again: *We couldn't sign you in. Please try again.* **3.** Sign in to Claude with a corporate account and confirm that access succeeds. **4.** Sign in to Claude with an account whose organization ID is not in the allowed list and confirm that access fails. Claude displays a message that access is restricted by the administrator: *Access restricted by* *network policy. Contact IT Administrator.*

<!-- page 2826 -->

**To verify with logs:**

Review the inline CASB logs to confirm that the FortiGate adds the header. Look for log entries where `useractivity` is the custom control and `operation` is the custom control action.

The inline CASB logs show that the FortiGate added the header, but they do not show whether the vendor allowed or rejected the sign-in. The tenant restriction is enforced by the vendor, so the FortiGate logs these requests with `action="monitor"` regardless of the result. Use steps 2 and 4 to confirm the result.

The following log entry shows that the FortiGate added the `anthropic-allowed-org-ids` header to a Claude sign-in request:

```
date=2026-10-28 time=17:41:40 logid="2500010002" type="utm" subtype="casb" eventtype="casb"
level="information" vd="root" policyid=1 policytype="policy" sessionid=9614 srcip=10.0.1.3
dstip=160.79.104.10 srcport=58920 dstport=443 srcintf="port1" dstintf="port3" proto=6
url="https://claude.ai/api/auth/verify_magic_link" action="monitor" profile="GenAI-tenant-
restrictions" saasapp="claude" useractivity="claude-tenant-restriction" operation="add-anthropic-
header" subaction="monitor" tenantmatch="missed" activitycategory="other" msg="CASB access was
monitored because it contained activity."
```

| **Field** | **Description** |
|---|---|
| `saasapp` | The SaaS application that FortiOS identified, such as `claude`. |
| `useractivity` | The custom control that matched the request. |
| `operation` | The custom control action that the FortiGate applied. If this field is present, the FortiGate added the header to the request. |
| `action`, `subaction` | `monitor`. The FortiGate allows the request and adds the header; the vendor decides whether to accept the sign-in. |
| **Field** | **Description** |
| `tenantmatch` | `missed`. The custom control adds a header but does not extract a tenant from the traffic, so there is no tenant to match. This value does not indicate that the request was blocked. |

<!-- page 2827 -->
