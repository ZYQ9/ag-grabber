---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Security Profiles"
title: "Inline CASB"
pages: [2402, 2422]
---

# Inline CASB

<!-- page 2402 -->

The inline CASB security profile enables the FortiGate to perform granular control over SaaS applications directly on firewall policies. The supported controls include:

| **Control** | **Description** |
|---|---|
| Privilege control | Specify the action to apply to user activities per application such as upload, download, share, delete, log in, and so on. See Privilege control on page 2404 for an example. |
| Safe search | On SaaS applications that support searching, enable and select the level of safe search. See Safe search on page 2407 for an example. |
| **Control** | **Description** |
| Tenant control | Allow only users belonging to specific domains to access the SaaS application. See Tenant control on page 2409 for an example. |
| Advanced tenant control | Allows for much more granular manipulation of HTTP requests, including custom headers and dynamic attribute mapping. See Advanced tenant control on page 2412 for an example. |
| UTM bypass | For each user activity, bypass further UTM scanning any of the following security profiles: • Antivirus • DLP • File filter • Video filter • Web filter See UTM bypass on page 2414 for an example. |

<!-- page 2403 -->

Administrators can customize their own SaaS applications, matching conditions, and custom controls and actions.

A firewall policy must use proxy-based inspection with a deep inspection SSL profile to apply the inline CASB profile and scan the traffic payload.

Inline CASB can be applied to a firewall policy or a proxy policy.

This feature is not supported on FortiGate models with 2 GB RAM or less. See Proxy-related features not supported on FortiGate 2 GB RAM models on page 114 for more information.

The Inline-CASB Application Definitions entitlement is licensed under the basic firmware and updates contract. To view the entitlement information, go to *System* *> FortiGuard* and expand the *Firmware, VM, and base subscriptions* section in the *Subscriptions > Licensed* tab.

**To enable inline CASB security profiles in the GUI:**

**1.** Go to *System > Feature Visibility*. **2.** Enable *Inline-CASB* in the *Security Features* section. **3.** Click *Apply*.

See Inline CASB examples on page 2403 for sample configurations.

## Inline CASB examples

The following examples are included:

- Privilege control on page 2404

- Safe search on page 2407

<!-- page 2404 -->

- Tenant control on page 2409

- Advanced tenant control on page 2412

- UTM bypass on page 2414

- Customized SaaS application and user activity on page 2417

### Privilege control

In this example, logging in to Microsoft Outlook is blocked by the privilege control settings in the inline CASB profile.

**To configure an inline CASB profile with privilege control in the GUI:**

**1.** Configure the inline CASB profile: **a.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **b.** Enter a *Name*, such as *outlook_test*. **c.** In the *SaaS Applications* table, click *Create new*. The *Create SaaS Application Rules* pane opens. **d.** Set the *Application* to *microsoft-outlook*, then click *Next*.

**e.** Enable *Logging*. **f.** In the *Privilege Control* table, select *login* and from the *Set Action* dropdown, select *Block*.

<!-- page 2405 -->

**g.** Click *OK*. **2.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. Edit an existing policy, or create a new one. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *Inline-CASB* and select the *outlook_test* profile. **d.** Set the *SSL Inspection* profile to one that uses deep inspection. **e.** Configure the other settings as needed. **f.** Click *OK*.

**To configure an inline CASB profile with privilege control in the CLI:**

**1.** Configure the inline CASB profile:

```
config casb profile
    edit "outlook_test"
        config saas-application
            edit "microsoft-outlook"
                config access-rule
                    edit "microsoft-outlook-login"
                        set action block
                    next
                end
            next
        end
    next
end
```

**2.** Configure the firewall policy:

<!-- page 2406 -->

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

**Sample log:**

```
1: date=2023-08-18 time=16:59:32 eventtime=1692403171962221884 tz="-0700" logid="2500010000"
type="utm" subtype="casb" eventtype="casb" level="warning" vd="vdom1" msg="CASB access was blocked
because it contained banned activity." policyid=6 sessionid=63635 srcip=10.1.100.195
dstip=20.190.190.130 srcport=61013 dstport=443 srcintf="port1" srcintfrole="undefined"
dstintf="port3" dstintfrole="undefined" proto=6 action="block" profile="outlook_test"
saasapp="microsoft-outlook" useractivity="microsoft-outlook-login" activitycategory="activity-
control"
```

<!-- page 2407 -->
### Safe search

In this example, safe search is configured for Google in the inline CASB profile.

**To configure an inline CASB profile with safe search in the GUI:**

**1.** Configure the inline CASB profile: **a.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **b.** Enter a *Name*, such as *google_test*. **c.** In the *SaaS Applications* table, click *Create new*. The *Create SaaS Application Rules* pane opens. **d.** Set the *Application* to *google*, then click *Next*.

**e.** Enable *Safe search*.

<!-- page 2408 -->

**f.** Click *OK*. **2.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. Edit an existing policy, or create a new one. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *Inline-CASB* and select the *google_test* profile. **d.** Set the *SSL Inspection* profile to one that uses deep inspection. **e.** Configure the other settings as needed. **f.** Click *OK*.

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

<!-- page 2409 -->

**Sample log:**

```
1: date=2023-08-18 time=17:01:36 eventtime=1692403295962385271 tz="-0700" logid="2500010002"
type="utm" subtype="casb" eventtype="casb" level="information" vd="vdom1" msg="CASB access was
monitored because it contained activity." policyid=7 sessionid=63774 srcip=10.1.100.195
dstip=142.250.217.98 srcport=61065 dstport=443 srcintf="port1" srcintfrole="undefined"
dstintf="port3" dstintfrole="undefined" proto=6 action="monitor" profile="google_test"
saasapp="google" useractivity="google-safe-search" activitycategory="safe-search-control"
```

### Tenant control

In this example, tenant control is configured for Microsoft in the inline CASB profile for the fortinet-us.com domain.

**To configure an inline CASB profile with tenant control in the GUI:**

**1.** Configure the inline CASB profile: **a.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **b.** Enter a *Name*, such as *microsoft_test*. **c.** In the *SaaS Applications* table, click *Create new*. The *Create SaaS Application Rules* pane opens. **d.** Set the *Application* to *microsoft*, then click *Next*.

**e.** Enable *Tenant control*. Click the *+* and enter *fortinet-us.com*.

<!-- page 2410 -->

**f.** Click *OK*. **2.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. Edit an existing policy, or create a new one. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *Inline-CASB* and select the *microsoft_test* profile. **d.** Set the *SSL Inspection* profile to one that uses deep inspection. **e.** Configure the other settings as needed. **f.** Click *OK*.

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

<!-- page 2411 -->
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

**3.** Attempt to log in to Microsoft Office 365 with another account with a different domain. **4.** The domain is invalid. The user is unable to log in, and an error message appears: *Your network* *administrator has blocked access*.

<!-- page 2412 -->

**Sample log:**

```
1: date=2023-08-18 time=17:09:25 eventtime=1692403765238967943 tz="-0700" logid="2500010002"
type="utm" subtype="casb" eventtype="casb" level="information" vd="vdom1" msg="CASB access was
monitored because it contained activity." policyid=8 sessionid=65108 srcip=10.1.100.195
dstip=20.189.173.15 srcport=61912 dstport=443 srcintf="port1" srcintfrole="undefined"
dstintf="port3" dstintfrole="undefined" proto=6 action="monitor" profile="microsoft_test"
saasapp="microsoft" useractivity="ms-tenant-control" activitycategory="tenant-control"
```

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

<!-- page 2413 -->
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

<!-- page 2414 -->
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

<!-- page 2415 -->

**To configure an inline CASB profile with UTM bypass in the GUI:**

**1.** Configure the inline CASB profile: **a.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **b.** Enter a *Name*, such as *dropbox_test*. **c.** In the *SaaS Applications* table, click *Create new*. The *Create SaaS Application Rules* pane opens. **d.** Set the *Application* to *dropbox*, then click *Next*.

**e.** Enable *Logging*. **f.** In the *Privilege Control* table, select *download-file* and from the *Set Action* dropdown, select *Bypass*.

The *Bypass UTM Profile(s)* pane opens. **g.** Click the *+* and set *Profile(s)* to *File Filter*.

<!-- page 2416 -->

**h.** Click *OK* to save the bypass UTM profile. **i.** Click *OK* to save the inline CASB profile **2.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*. Edit an existing policy, or create a new one. **b.** Set the *Inspection Mode* to *Proxy-based*. **c.** In the *Security Profiles* section, enable *Inline-CASB* and select the *dropbox_test* profile. **d.** Set the *SSL Inspection* profile to one that uses deep inspection. **e.** Configure the other settings as needed. **f.** Click *OK*.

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

<!-- page 2417 -->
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
1: date=2023-08-18 time=17:15:29 eventtime=1692404129378193492 tz="-0700" logid="2500010001"
type="utm" subtype="casb" eventtype="casb" level="information" vd="vdom1" msg="CASB access was
allowed although it contained activity." policyid=9 sessionid=65452 srcip=10.1.100.195
dstip=162.125.1.15 srcport=62110 dstport=443 srcintf="port1" srcintfrole="undefined"
dstintf="port3" dstintfrole="undefined" proto=6 action="bypass" profile="dropbox_test"
saasapp="dropbox" useractivity="dropbox-download-file" activitycategory="activity-control"
```

### Customized SaaS application and user activity

In this example, a custom SaaS application is created (pc4) with a custom user action. When a user accesses pc4.qa.fortinet.com/virus, they are redirected to pc4.qa.fortinet.com/testweb/testweb.htm.

<!-- page 2418 -->

**To configure a customized inline CASB profile in the GUI:**

**1.** Configure the inline CASB profile: **a.** Go to *Security Profiles > Inline-CASB* and click *Create new*. **b.** Enter a *Name*, such as *custom_test*. **c.** In the *SaaS Applications* table, click *Create new*. The *Create SaaS Application Rules* pane opens. **d.** In the *Application* dropdown, click the *+* to create a custom entry. The *Create Inline-CASB SaaS* *Application* pane opens. **e.** Enter the *Name* (*pc4*) and *Domains* (*pc4.qa.fortinet.com*), then click *OK*.

**f.** Select *pc4* and click *Next*. **g.** Configure the custom control and action: **i.** In the *Custom Controls* table, *Create new*. The *Create Custom Control* pane opens. **ii.** Enter a *Name*, such as *pc4-virus_test_replace*. **iii.** Set *Apply when HTTP packet matches* to *All of the following*. **iv.** Enable *URL path* and enter */virus*.

<!-- page 2419 -->

**v.** In the *Application-Defined Controls* table, *Create new*. The *Create Custom Control Action* pane opens. **vi.** Enter a *Name*, such as *virus_replace_operation*. **vii.** Set the *Control Type* to *Edit URL path*. **viii.** Set the *Action* to *Replace path with value*. **ix.** Set the *Path* to */virus*. **x.** Set the *Value* to */testweb/testweb.html*.

<!-- page 2420 -->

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

<!-- page 2421 -->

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

<!-- page 2422 -->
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
