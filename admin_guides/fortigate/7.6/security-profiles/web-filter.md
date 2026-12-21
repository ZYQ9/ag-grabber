---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Security Profiles"
title: "Web filter"
pages: [2260, 2321]
---

# Web filter

<!-- page 2260 -->

Web filtering feature offers a flexible and effective solution to control and manage internet usage within your organization, tailored to your specific requirements and objectives. It’s a powerful tool for enhancing productivity and maintaining a secure digital environment. This feature has the ability to restrict users from accessing certain websites or Uniform Resource Locators (URLs) by inhibiting the users’ browsers from loading the pages linked to these particular sites onto their devices.

Web filtering serves as the primary shield against attacks originating from the web. The FortiGuard URL Filtering Service provides comprehensive threat protection to address threats including ransomware, credential-theft, phishing, and other web-borne attacks. It uses AI-driven behavior analysis and correlation to block unknown malicious URLs almost immediately, with near-zero false negatives. The FortiGate’s WAD daemon sends the URLs to FortiGuard in real-time for category determination.

This section includes information about web filter techniques and configurations:

- Web filter introduction on page 2260

- Advanced CLI configuration on page 2291

- Configuration examples on page 2311

## Web filter introduction

Web filtering restricts or controls user access to web resources and can be applied to firewall policies using either policy-based or profile-based NGFW mode.

In FortiOS, there are three main components of web filtering:

Web content filter: blocks web pages containing words or patterns that you specify.

- 

- URL filter: uses URLs and URL patterns to block or exempt web pages from specific sources, or block malicious URLs discovered by FortiSandbox.

- FortiGuard Web Filtering service: provides many additional categories you can use to filter web traffic.

<!-- page 2261 -->

These components interact with each other to provide maximum control over what users on your network can view and protect your network from many internet content threats.

Web filters are applied in the following order:

**1.** URL filter **2.** FortiGuard Web Filtering **3.** Web content filter **4.** Web script filter **5.** Antivirus scanning

FortiOS includes three preloaded web filter profiles:

- *default*

- *monitor-all* (monitors and logs all URLs visited, flow-based)

- *wifi-default* (default configuration for offloading WiFi traffic)

You can customize these profiles, or you can create your own to manage network user access.

Some features of this functionality require a subscription to FortiGuard Web Filtering.

### Web filter techniques

Web filtering is a crucial aspect of cybersecurity, helping organizations protect their digital systems from threats and ensure safe internet usage. A range of techniques and tools are employed to ensure a secure, reliable, and safe digital environment for organizations.

The following table describes some of the industry standard techniques that are used for Web filtering and if they can be configured in the GUI or CLI.

| **Technique** | **Description** | **GUI** | **CLI** |
|---|---|---|---|
| URL filtering | Blocks access to websites based on their URLs. See for more information. | ✓ | ✓ |
| Category-based filtering | The FortiGuard URL Filtering Service provides comprehensive threat protection to address threats including ransomware, credential-theft, phishing, and other web-borne attacks. See FortiGuard filter on page 2264 for more information. | ✓ | ✓ |
| Image and video filtering | Remove explicit results, such as sexual content or graphic violence, that a user may encounter when conducting a search through a search engine. See Search engines on page 2275 for more information. | ✓ | ✓ |
| Content filtering | Block access based on specific keywords or patterns present on a web page. See Web content filter on page 2285 for more information. | ✓ | ✓ |
| Credential phishing | Scans for corporate credentials submissions to external websites |  | ✓ |
| **Technique** | **Description** | **GUI** | **CLI** |
| preventing | and cross-references those entries with legitimate corporate credentials. See Credential phishing prevention on page 2292 for more information. |  |  |
| Blocklists and allowlists | Curate lists of prohibited and permitted websites. See FortiGuard category external feed on page 4558 for more information. | ✓ | ✓ |
| Web filter plugin | Extension that you can install on your web browser to enforce Web Filter rules. See Web browser plugin for HTTPS web filtering in the FortiClient Administration Guide for more information. | ✓ | ✓ |
| Endpoint filtering | Control and regulate access to websites at the level of individual devices in a network. See Web & Video Filter in the FortiClient Administration Guide for more information. | ✓ | ✓ |
| Websense web filtering service | Send traffic to the third-party web filtering service for rating and approval checking. See Websense Integrated Services Protocol on page 2300 for more information. |  | ✓ |

<!-- page 2262 -->

See Configuring a web filter profile on page 2262 for more information.

### Configuring a web filter profile

Web filtering restricts or controls user access to web resources and can be applied to firewall policies using either policy-based or profile-based NGFW mode.

The feature set setting (proxy or flow) in the web filter profile must match the inspection mode setting (proxy or flow) in the associated firewall policy. For example, a flow-based web filter profile must be used with a flow-based firewall policy. An SSL inspection profile (such as the certificate-inspection profile) and a web filter profile must both be selected in the associated firewall policy. See SSL & SSH Inspection on page 2631.

Some web filter profile options can only be configured in the CLI. See Advanced CLI configuration on page 2291 and the FortiOS CLI Reference for more information.

**To configure a web filter profile:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*. **2.** Configure the following settings:

| *Name* | Enter a unique name for the profile. |
|---|---|
| *Comments* | (Optional) Enter a comment. |
| *Feature set* | Select the feature set for the profile. The feature set mode must match the inspection mode used in the associated firewall policy. • Flow-based • Proxy-based |
|  | Additional options are available in proxy-based mode and are identified in the GUI with a P icon. See Inspection mode feature comparison on page 2154. If the *Feature set* option is not visible, enter the following in the CLI: `config system settings` `set gui-proxy-inspection enable` `end` |
| *FortiGuard Category Based* *Filter* | Enable to use the category-based filters from FortiGuard. A default action is assigned to each category, and you can change the action. See FortiGuard filter on page 2264. |

| *Category Usage* *Quota* | This option is available in proxy-based mode and can be applied to categories set to *Monitor*, *Warning*, and *Authenticate*. See Category usage quota on page 2272. |
|---|---|

| *Allow users to override* *blocked categories* | Enable to allow certain users or user groups to override websites blocked by web filtering profiles for a specified length of time. See Web profile override on page 2685. |
|---|---|

| *Groups that can* *override* | Select one or more user groups that can override blocked websites. The user group must be specified as the Source in the firewall policies using this profile. |
|---|---|
| *Profile Name* | Select what web filter profiles can be overridden. |
| *Switch applies to* | Specify whether the override applies to a User, User Group, or IP address. Alternately select Ask to prompt the user to log in to access the web page. |
| *Switch duration* | Select *Predefined* to specify how many days, hours, and minutes to allow the override. Select Ask to prompt the user to specify how long to allow the override. |

> *Search Engines*

| *Enfore 'Safe* *Search' on Google,* *Yahoo!, Bing,* *Yandex* | Enable to prevent explicit websites and images from appearing in search results. See Safe search on page 2275. |
|---|---|
| *Restrict YouTube* *Access* | Enable to filter out potentially mature videos. See Restrict Google account usage to specific domains on page 2290. |
| *Log all search* *keywords* | This option is available in proxy-based mode. Enable to log all search phrases. See Log all search keywords on page 2277. |

> *Static URL Filter*

| *Block invalid URLs* | Enable to block websites when their SSL certificate CN field lacks a valid domain name. See Block invalid URLs on page 2278. |
|---|---|
| *URL Filter* | Enable to specify URL patterns and an action for FortiGate to take when matching URL patterns are found in traffic. See URL filter on page 2278. |
| *Block malicious* *URLs discovered* *by FortiSandbox* | Enable to block malicious URLs found by FortiSandbox. Requires FortiGate to be connected to a registered FortiSandbox. See Block malicious URLs discovered by FortiSandbox on page 2284. |
| *Content Filter* | Enable to specify word or patterns to be used to identify and control access to web pages. See Web content filter on page 2285. |

> *Rating Options*

| *Allow websites* *when a rating error* *occurs* | Enable to allow access to websites that return a rating error from the FortiGuard Web Filter service. See Allow websites when a rating error occurs on page 2288. |
|---|---|
| *Rate URLs by* *domain and IP* *address* | Enable for FortiGate to always send both the URL domain name and the TCP/IP packet's IP address (except for private IP addresses) to FortiGuard for rating. See Rate URLs by domain and IP address on page 2289. |

> *Proxy Options*

| *Restrict Google* *account usage to* *specific domains* | This option is available in proxy-based mode. Enable to block access to certain Google accounts and services. See Restrict Google account usage to specific domains on page 2290. |
|---|---|
| *HTTP POST Action* | Enable to specify how to handle HTTP POST traffic. See HTTP POST action on page 2290. |
| *Remove Java* *Applets* | This option is available in proxy-based mode. Enable to remove Java applets from web traffic. See Remove Java applets, ActiveX, and cookies on page 2291. |
| *Remove ActiveX* | This option is available in proxy-based mode. Enable to remove ActiveX from web traffic. See Remove Java applets, ActiveX, and cookies on page 2291. |
| *Remove Cookies* | Enable to remove cookies from web traffic. See Remove Java applets, ActiveX, and cookies on page 2291. |

<!-- page 2263 -->

<!-- page 2264 -->

**3.** Click *OK*.

### FortiGuard filter

The FortiGuard filter enhances the web filter features by sorting billions of web pages into a wide range of categories that users can allow or block.

The FortiGuard Web Filtering service includes over 45 million individual website ratings that apply to more than two billion pages. When the FortiGuard filter is enabled in a web filter profile and applied to firewall policies, if a request for a web page appears in traffic controlled by one of the firewall policies, the URL is sent to the nearest FortiGuard server. The URL category or rating is returned. If the category is blocked, the FortiGate shows a replacement message in place of the requested page. If the category is not blocked, the page request is sent to the requested URL as normal.

To use this service, you must have a valid FortiGuard license.

The following actions are available:

<!-- page 2265 -->

| **FortiGuard web** **filter action** | **Description** |
|---|---|
| **Allow** | Permit access to the sites in the category. |
| **Monitor** | Permit and log access to sites in the category. User quotas can be enabled for this option (see Category usage quota on page 2272). |
| **Block** | Prevent access to the sites in the category. Users trying to access a blocked site see a replacement message indicating the site is blocked. |
| **Warning** | Display a message to the user allowing them to continue if they choose. |
| **Authenticate** | Require the user to authenticate with the FortiGate before allowing access to the category or category group. |
| **Disable** | Remove the category from the from the web filter profile. This option is only available for local or remote categories from the right-click menu. |

### FortiGuard web filter categories

FortiGuard has many web filter categories, including two local categories and a special remote category. Refer to the following table for more information:

| **FortiGuard web filter** **category** | **Where to find more information** |
|---|---|
| All URL categories | See Web Filter Categories. |
| Local categories | See Web rating override on page 2674. |
| Remote category | See External feeds on page 4544. |

The priority of categories is local category > external category > FortiGuard built-in category. If a URL is configured as a local category, it only follows the behavior of the local category and not the external or FortiGuard built-in category.

### Blocking a web category

The following example shows how to block a website based on its category. The Information Technology category (category 52) will be blocked.

**To block a category in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *FortiGuard category based filter* section, select *Information Technology*, then click *Block*.

<!-- page 2266 -->

**3.** Configure the remaining settings as needed. **4.** Click *OK*.

**To block a category in the CLI:**

```
config webfilter profile
    edit "webfilter"
        config ftgd-wf
            unset options
            config filters
                edit 1
                    set category 52
                    set action block
                next
            end
        end
    next
end
```

You can use the `get webfilter categories` command to determine the web filtering category that corresponds to a given category ID.

**To verify that the category is blocked:**

**1.** Go to a website that belongs to the blocked category, such as www.fortinet.com. The page should be blocked and display a replacement message.

<!-- page 2267 -->

**To view the log of a blocked website in the GUI:**

**1.** Go to *Log & Report > Security Events*. **2.** Click the *Web Filter* card name. **3.** Select an entry with *blocked* in the *Action* column and click *Details*.

**4.**

**To view the log of a blocked website in the CLI:**

```
  # execute log filter category utm-webfilter
  # execute log display
  4: date=2023-08-08 time=13:25:31 eventtime=1691526331836645153 tz="-0700" logid="0316013056"
  type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="root" policyid=1
  poluuid="4a4b9d00-e471-51ed-71ec-c1a3bc8f773c" policytype="policy" sessionid=254529 srcip=1.1.1.2
  srcport=60836 srccountry="Australia" srcintf="internal7" srcintfrole="lan" srcuuid="45eec070-e471-
  51ed-4b1c-930f37c5d882" dstip=44.240.173.227 dstport=443 dstcountry="United States" dstintf="wan1"
  dstintfrole="wan" dstuuid="45eec070-e471-51ed-4b1c-930f37c5d882" proto=6 service="HTTPS"
  hostname="www.fortinet.com" profile="default" action="blocked" reqtype="direct"
url="https://www.fortinet.com/" sentbyte=517 rcvdbyte=0 direction="outgoing" msg="URL belongs to a
denied category in policy" ratemethod="domain" cat=52 catdesc="Information Technology"
```

<!-- page 2268 -->
### Allowing users to override blocked categories

There is an option to allow users with valid credentials to override blocked categories.

**To allow users to override blocked categories in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** Enable *Allow users to override blocked categories*. **3.** Enter information in the following fields:

| *Groups that can override* | Add the user group that will be allowed to override. |
|---|---|
| *Profile Name* | Add the web filter profile the overridden group will use. This cannot be the same profile as its own. |
| *Switch applies to* | Select *User*, *User Groups*, *IP*, or *Ask*. |
| *Switch Duration* | Select either *Predefined* to specify a duration, or *Ask* for user input. |

**4.** Configure the other settings as needed.

**5.** Click *OK*.

**To allow users to override blocked categories in the CLI:**

```
config webfilter profile
    edit "webfilter"
        set ovrd-perm bannedword-override urlfilter-override fortiguard-wf-override contenttype-
check-override
        config override
            set ovrd-user-group "radius_group"
            set profile "webfilter"
        end
        config ftgd-wf
            unset options
        end
    next
end
```

<!-- page 2269 -->
### Issuing a warning on a web category

The following example shows how to issue a warning when a user visits a website in a specific category (Information Technology, category 52).

**To configure a warning for a category in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *FortiGuard category based filter* section, select *Information Technology*, then click *Warning*. **3.** Set the *Warning Interval*, then click *OK*. The warning interval is the amount of time until the warning appears again after the user proceeds past it.

**4.** Configure the remaining settings as needed. **5.** Click *OK*.

**To configure a warning for a category in the CLI:**

```
config webfilter profile
    edit "webfilter"
        config ftgd-wf
            unset options
            config filters
                edit 1
                    set category 52
                    set action warning
                next
            end
        end
    next
end
```

**To verify that the warning works:**

**1.** Go to a website that belongs to the category, such as www.fortinet.com. **2.** On the warning page, click *Proceed* or *Go Back*.

<!-- page 2270 -->

### Authenticating a web category

The following example shows how to authenticate a website based on its category (Information Technology, category 52).

**To authenticate a category in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and edit or create a new web filter profile. **2.** In the *FortiGuard category based filter* section, select *Information Technology*, then click *Authenticate*. **3.** Set the *Warning Interval* and select one or more user groups, then click *OK*. **4.** Configure the remaining settings as needed. **5.** Click *OK*.

**To authenticate a category in the CLI:**

```
config webfilter profile
    edit "webfilter"
        config ftgd-wf
            unset options
            config filters
                edit 1
                    set category 52
                    set action authenticate
                    set auth-usr-grp "local_group"
                next
            end
        end
    next
end
```

<!-- page 2271 -->
**To verify that you have configured authentication:**

**1.** Go to a website that belongs to the category, such as www.fortinet.com. **2.** On the warning page, click *Proceed*.

**3.** Enter the username and password for the configured user group, then click *Continue*.

### Customizing the replacement message page

When the category action is *Block*, *Warning*, or *Authenticate*, you can customize the replacement message page that a user sees.

**To customize the replacement message page:**

**1.** Go to *Security Profiles > Web Filter* and edit or create a new web filter profile. **2.** In the *FortiGuard category based filter* section, right-click on a category and select *Customize*.

<!-- page 2272 -->

**3.** Select a *Replacement Message Group*. See Replacement message groups on page 3974 for details. **4.** Optionally, click *Edit FortiGuard Block Page* or *Edit FortiGuard Warning Page* to make modifications. **5.** Click *Save*. **6.** Configure the remaining settings as needed. **7.** Click *OK*.

### Customizing the CA certificate

When accessing a HTTPS webpage, in order to intercept the connection and perform an override, warning, or authentication, the connection must be proxied and the warning and/or authentication page must be signed with FortiGate’s CA certificate. The client accessing the page must trust the CA in order to avoid certificate errors while browsing.

When applying the web filter profile to a firewall policy, an SSL inspection profile must also be selected.

**To apply a custom certificate to the SSL inspection profile in the GUI:**

**1.** Go to *Security Profiles > SSL/SSH Inspection* and click *Create New*, or edit an existing profile. **2.** Under *SSL Inspection Options*, set *CA certificate* to the desired custom CA certificate. **3.** Click *OK*. **4.** On the client endpoints, ensure this custom CA is trusted.

**To apply a custom certificate to the SSL inspection profile in the CLI:**

```
config firewall ssl-ssh-profile
    edit <name>
        set caname <custom_CA_certificate>
    next
end
```

### Category usage quota

In addition to using category and classification blocks and overrides to limit user access to URLs, you can set a daily quota by category, category group, or classification. Quotas allow access for a specified length of time or a specific bandwidth, and are calculated separately for each user. Quotas are reset daily at midnight.

Quotas can be set for the *Monitor*, *Warning*, or *Authenticate* actions. Once the quota is reached, the traffic is blocked and the replacement message page displays.

Quotas are only available in proxy-based inspection mode.

<!-- page 2273 -->

### Configuring a quota

The following example shows how to set a time quota for the education category (category 30).

**To configure a quota in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** For *Feature set*, select *Proxy-based*. **3.** In the *FortiGuard category based filter* section, scroll to the *General Interest - Personal* and click the *+* to expand the section. **4.** Select *Education*, then click *Monitor*.

**5.** In the *Category Usage Quota* section, click *Create New*. The *New/Edit Quota* pane opens. **6.** In the *Category* field, select *Education*. **7.** For the *Quota Type*, select *Time* and set the *Total quota* to 5 minutes.

**8.** Click *OK*. The entry appears in the table.

<!-- page 2274 -->

**9.** Configure the other settings as needed. **10.** Click *OK*.

**To configure a quota in the CLI:**

```
config webfilter profile
    edit "webfilter"
        config ftgd-wf
           unset options
           config filters
              edit 1
                 set category 30
              next
           end
           config quota
              edit 1
                 set category 30
                 set type time
                 set duration 5m
              next
           end
        end
    next
end
```

**To verify the quota usage:**

**1.** Go to a website that belongs to the education category, such https://www.harvard.edu/. You can view websites in that category at the moment. **2.** In FortiOS, go to *Dashboard > FortiGuard Quota Monitor* to check the used and remaining time.

**3.** When the quota reaches its limit, traffic is blocked and the replacement page displays.

<!-- page 2275 -->

### Search engines

This topic gives examples of the following advanced filter features:

- Safe search on page 2275

- Restrict YouTube and Vimeo access on page 2276

- Log all search keywords on page 2277

### Safe search

This setting applies to popular search sites and prevents explicit websites and images from appearing in search results.

The supported search sites are:

- Google

- Yahoo

- Bing

- Yandex

**To enable safe search in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *Search Engines* section, enable *Enforce 'Safe Search' on Google, Yahoo!, Bing, Yandex*.

**3.** Click *OK*.

<!-- page 2276 -->

**To enable safe search in the CLI:**

```
config webfilter profile
    edit "webfilter"
        config web
            set safe-search url header
        end
    next
end
```

### Restrict YouTube and Vimeo access

The *Restrict YouTube access* setting in the video filter profile adds the HTTP header `YouTube-Restrict:` `Strict` or `YouTube-Restrict: Moderate` into the HTTP request when enabled. When YouTube reads this header, it applies the appropriate content restriction based on the selected mode. YouTube Restricted Mode is an optional setting that filters out potentially mature videos while leaving a large number of videos still available (see Restrict YouTube content available to users and Manage your organization's YouTube settings for more information). Google defines the restricted YouTube access modes as follows:

- Strict Restricted YouTube access: this setting is the most restrictive. Strict Restricted Mode does not block all videos, but works as a filter to screen out many videos based on an automated system, while leaving some videos still available for viewing.

- Moderate Restricted YouTube access: this setting is similar to Strict Restricted Mode but makes a much larger collection of videos available.

**To restrict YouTube access in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *Search Engines* section, enable *Enforce 'Safe Search' on Google, Yahoo!, Bing, Yandex* to display the *Restrict YouTube Access* option.

When `safe-search` is set to `header` in the CLI, the *Restrict YouTube Access* option is visible in the GUI. **3.** Enable *Restrict YouTube Access* and select either *Strict* or *Moderate*.

**4.** Click *OK*.

It is recommended to set `safe-search` to `url` and `header` because some search engines, such as Google, use the URL, and other search engines, such as Bing, use the header. When you enable *Enforce 'Safe Search' on Google, Yahoo!, Bing, Yandex* in the GUI, `safe-search` is set to `url header` in the CLI.

<!-- page 2277 -->

**To restrict YouTube access in the CLI:**

```
config webfilter profile
    edit <name>
        config web
            set safe-search url header
            set youtube-restrict {none | strict | moderate}
        end
    next
end
```

The file filter profile includes a setting to restrict Vimeo access, which can only be configured in the CLI.

**To restrict Vimeo access:**

```
config webfilter profile
    edit <name>
        config web
            set safe-search url header
            set vimeo-restrict {7 | 134}
        end
    next
end
```

| `vimeo-restrict {7 \| 134}` | Set the Vimeo restriction: • 7: do not show mature content • 134: do not show unrated and mature content |
|---|---|

### Log all search keywords

Use this setting to log all search phrases.

This filter is only available in proxy-based inspection mode.

**To enable logging search keywords in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *Search Engines* section, enable *Log all search keywords*. **3.** Click *OK*.

**To enable logging search keywords in the CLI:**

```
config webfilter profile
    edit "webfilter"
        config web
            set log-search enable
        end
    next
end
```

<!-- page 2278 -->
### Static URL filter

This topic gives examples of the following advanced filter features:

- Block invalid URLs on page 2278

- URL filter on page 2278

- Disabling simple type URL filter from blocking subdomains on page 2284

- Block malicious URLs discovered by FortiSandbox on page 2284

- Web content filter on page 2285

### Block invalid URLs

Use this setting to block websites when their SSL certificate CN field does not contain a valid domain name.

This option also blocks URLs that contains spaces. If there is a space in the URL, it must be written as *%20* in the URL path.

**To block invalid URLs in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *Static URL Filter* section, enable *Block invalid URLs* .

**3.** Click *OK*.

**To block invalid URLs in the CLI:**

```
config webfilter profile
    edit "webfilter"
        set options block-invalid-url
    next
end
```

### URL filter

The URL filter uses specific URLs with patterns containing text and regular expressions so the FortiGate can process the traffic based on the filter action (exempt, block, allow, monitor) and web pages that match the criteria. Once a URL filter is configured, it can be applied to a firewall policy.

<!-- page 2279 -->

The following filter types are available:

| **URL filter type** | **Description** |
|---|---|
| **Simple** | The FortiGate tries to strictly match the full context. For example, if you enter *www.facebook.com* in the *URL* field, it only matches traffic with *www.facebook.com*. It won't match *facebook.com* or *message.facebook.com*. One exception is subdomains. For example, if you specify *slack.com* in the URL field, this will match *hooks.slack.com* as well. When the FortiGate finds a match, it performs the selected URL action. |
| **Regular** **expression/** **wildcard** | The FortiGate tries to match the pattern based on the rules of regular expressions or wildcards. For example, if you enter **fa** in the *URL* field, it matches all the content that has *fa* such as *www.facebook.com*, *message.facebook.com*, *fast.com*, and so on. When the FortiGate finds a match, it performs the selected URL action. |

For more information, see the URL Filter expressions technical tip in the Knowledge Base.

The following actions are available:

| **URL filter action** | **Description** |
|---|---|
| **Exempt** | The traffic is allowed to bypass the remaining FortiGuard web filters, web content filters, web script filters, antivirus scanning, and DLP proxy operations. |
| **Block** | The FortiGate denies or blocks attempts to access any URL that matches the URL pattern. A replacement message is displayed. |
| **Allow** | The traffic is passed to the remaining FortiGuard web filters, web content filters, web script filters, antivirus proxy operations, and DLP proxy operations. If the URL does not appear in the URL list, the traffic is permitted. |
| **Monitor** | The traffic is processed the same way as the *Allow* action. For the *Monitor* action, a log message is generated each time a matching traffic pattern is established. |

The exempt URL filter action can be configured to bypass all or certain scanning and filtering operations. This setting can only be configured in the CLI.

If the `action` is set to `exempt`, use `set exempt` to select the scanning and filtering operations that exempt URLs skip.

```
config webfilter urlfilter
    edit <id>
        config entries
            edit <id>
                set action exempt
                set exempt {av web-content activex-java-cookie dlp fortiguard range-block pass
antiphish all}
            next
        end
    next
end
```

<!-- page 2280 -->
| **Option** | **Description** |
|---|---|
| `av` | Antivirus scanning |
| `web-content` | Web filter content matching |
| `activex-java-` `cookie` | ActiveX, Java, and cookie filtering |
| `dlp` | DLP scanning |
| `fortiguard` | FortiGuard web filtering |
| `range-block` | Range block feature |
| `pass` | Pass single connection from all |
| `antiphish` | Antiphish credential checking |
| `all` | Exempt from all scanning and filtering operations listed above |

These exempt options are not visible in the GUI. Setting the URL filter *Action* to *Exempt* will exempt URLs from all security profiles.

In the following example, a URL filter will be created to block the facebook.com URL using a wildcard.

**To create a URL filter for Facebook in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *Static URL Filter* section, enable *URL Filter*. **3.** Click *Create New*. The *New URL Filter* pane opens. **4.** For URL, enter **facebook.com*, for *Type*, select *Wildcard*, and for *Action*, select *Block*.

**5.** Click *OK*. The entry appears in the table.

<!-- page 2281 -->

**6.** Configure the other settings as needed. **7.** Click *OK*.

**To apply the web filter profile to a firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Edit a policy, or create a new one. **3.** In the *Security Profiles* section, enable *Web Filter* and select the profile that you created. **4.** Set *SSL Inspection* to *certificate-inspection*.

The *no-inspection* profile does not perform SSL inspection, so it should not be selected with other UTM profiles.

**5.** Configure the other settings as needed. **6.** Click *OK*.

**To create a URL filter for Facebook in the CLI:**

```
config webfilter urlfilter
    edit 1
        set name "webfilter"
        config entries
            edit 1
                set url "*facebook.com"
                set type wildcard
                set action block
            next
        end
    next
end
```

<!-- page 2282 -->
**To apply the URL filter to a web filter profile in the CLI:**

```
config webfilter profile
    edit "webfilter"
        config web
            set urlfilter-table 1
        end
        config ftgd-wf
            ...
        end
    next
end
```

**To apply the web filter profile to a firewall policy in the CLI:**

```
config firewall policy
    edit 1
        set name "WF"
        set srcintf "wan2"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set logtraffic all
        set webfilter-profile "webfilter"
        set ssl-ssh-profile "certificate-inspection"
        set nat enable
    next
end
```

<!-- page 2283 -->
Verify the URL filter results by going to a blocked website. For example, when you go to the Facebook website, the replacement message appears:

**To customize the URL web page blocked message:**

**1.** Go to *System > Replacement Messages*. **2.** In the *HTTP* section, select *URL Block Page* and click *Edit*. **3.** Edit the HTML to customize the message. See Replacement messages on page 3970 for more information.

**To check web filter logs in the GUI:**

**1.** Go to *Log & Report > Security Events*. **2.** Click the *Web Filter* card name. **3.** If there are a lot of log entries, click *Add Filter* and select *Event Type > urlfilter* to display logs generated by the URL filter.

<!-- page 2284 -->

**To check web filter logs in the CLI:**

```
# execute log filter category utm-webfilter
# execute log display
2: date=2023-08-10 time=15:02:25 eventtime=1691704944982929658 tz="-0700" logid="0315012544"
type="utm" subtype="webfilter" eventtype="urlfilter" level="warning" vd="root" urlfilteridx=1
urlfilterlist="webfilter" policyid=1 poluuid="4a4b9d00-e471-51ed-71ec-c1a3bc8f773c"
policytype="policy" sessionid=4198 srcip=1.1.1.2 srcport=55044 srccountry="Australia"
srcintf="internal7" srcintfrole="lan" srcuuid="45eec070-e471-51ed-4b1c-930f37c5d882"
dstip=157.240.3.35 dstport=443 dstcountry="United States" dstintf="wan1" dstintfrole="wan"
dstuuid="45eec070-e471-51ed-4b1c-930f37c5d882" proto=6 service="HTTPS" hostname="www.facebook.com"
profile="webfilter" action="blocked" reqtype="direct" url="https://www.facebook.com/" sentbyte=812
rcvdbyte=0 direction="outgoing" urlsource="Local URLfilter Block" msg="URL was blocked because it
is in the URL filter list" crscore=30 craction=8 crlevel="high"
```

### Disabling simple type URL filter from blocking subdomains

By default, a URL filter of type Simple will block subdomains. For example, specifying *slack.com* will match *hooks.slack.com* as well as *help.slack.com*.

**To disable the inclusion of subdomains:**

```
config webfilter urlfilter
    edit <id>
        set include-subdomains {enable | disable}
    next
end
```

The set `include-subdomain` option only applies to Simple type entries.

### Block malicious URLs discovered by FortiSandbox

This setting blocks malicious URLs that FortiSandbox finds. Your FortiGate must be connected to a registered FortiSandbox.

For information on configuring FortiSandbox, see Using FortiSandbox post-transfer scanning with antivirus on page 2215 and Using FortiSandbox inline scanning with antivirus on page 2217.

**To block malicious URLs discovered by FortiSandbox in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *Static URL Filter* section, enable *Block malicious URLs discovered by FortiSandbox*.

<!-- page 2285 -->

**3.** Click *OK*.

**To block malicious URLs discovered by FortiSandbox in the CLI:**

```
config webfilter profile
    edit "webfilter"
        config web
            set blocklist enable
        end
    next
end
```

### Web content filter

You can control access to web content by blocking webpages containing specific words or patterns. This helps to prevent access to pages with questionable material. You can specify words, phrases, patterns, wildcards, and regular expressions to match content on webpages. You can use multiple web content filter lists and select the best one for each web filter profile.

The maximum number of web content patterns in a list depends on the model of the device. To find the maximum number of web content patterns allowed for a device, go to the Maximum Values Table (https://docs.fortinet.com/max-value-table). Select the software version and models, and click *Go*. Maximum values are displayed. In the *Search* box, enter *webfilter.content:entries* to find the maximum number.

When configuring a web content filter list, the following patterns are available:

| **Web content** **pattern type** | **Description** |
|---|---|
| **Wildcard** | Use this setting to block or exempt one word or text strings of up to 80 characters. You can also use wildcard symbols such as *?* or *** to represent one or more characters. For example, a wildcard expression *forti*.com* matches *fortinet.com* and *fortiguard.com*. The *** represents any character appearing any number of times. |
| **Regular** **expression** | Use this setting to block or exempt patterns of regular expressions that use some of the same symbols as wildcard expressions, but for different purposes. In regular expressions, *** represents the character before the symbol. For example, *forti*.com* matches *fortiii.com* but not *fortinet.com* or *fortiice.com*. In this case, the symbol *** represents *i* appearing any number of times. |

The web content filter scans the content of every webpage that is accepted by a firewall policy. The system administrator can specify banned words and phrases and attach a numerical value (or score) to the importance of those words and phrases. When the web content filter scan detects banned content, it adds the scores of banned words and phrases found on that page. If the sum is higher than a threshold set in the web filter profile, the FortiGate blocks the page.

The default score for web content filter is 10 and the default threshold is 10. This means that by default, a webpage is blocked by a single match. These settings can only be configured in the CLI.

Banned words or phrases are evaluated according to the following rules:

- The score for each word or phrase is counted only once, even if that word or phrase appears many times in the webpage.

<!-- page 2286 -->

- The score for any word in a phrase without quotation marks is counted.

- The score for a phrase in quotation marks is counted only if it appears exactly as written.

The following table is an example of how rules are applied to the webpage contents . For example, a webpage contains only this sentence:

*The score for each word or phrase is counted only once, even if that word or phrase appears many times in the* *webpage.*

| **Banned** **pattern** | **Assigned** **score** | **Score** **added to** **the sum** **for the** **entire** **page** | **Threshold** **score** | **Comment** |
|---|---|---|---|---|
| word | 20 | 20 | 20 | Appears twice but is only counted once. The webpage is blocked. |
| word phrase | 20 | 40 | 20 | Each word appears twice but is only counted once, giving a total score of 40. The webpage is blocked. |
| word sentence | 20 | 20 | 20 | *word* appears twice and *sentence* does not appear, but since any word in a phrase without quotation marks is counted, the score for this pattern is 20. The webpage is blocked. |
| "word sentence" | 20 | 0 | 20 | This phrase does not appear exactly as written. The webpage is allowed. |
| "word or phrase" | 20 | 20 | 20 | This phrase appears twice but is only counted once. The webpage is blocked. |

**To configure a web content filter in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *Static URL Filter* section, enable *Content Filter*. **3.** In the table, click *Create New*. The *New Web Content Filter* pane opens. **4.** Configure the following settings:

| Pattern Type | Regular Expression |
|---|---|
| Pattern | fortinet |
| Language | Western |
| Action | Block |
| Status | Enable |

<!-- page 2287 -->

**5.** Click *OK*. The entry appears in the table.

**6.** Configure the other settings as needed. **7.** Click *OK*.

**To configure a web content filter in the CLI:**

**1.** Create the content (banned word) table:

```
config webfilter content
   edit 1
      set name "webfilter"
      config entries
         edit "fortinet"
           set pattern-type regexp
           set status enable
           set lang western
           set score 10
           set action block
         next
      end
   next
end
```

**2.** Apply the content table to the web filter profile:

```
config webfilter profile
   edit "webfilter"
      config web
         set bword-threshold 10
         set bword-table 1
      end
      config ftgd-wf
         unset options
      end
   next
end
```

<!-- page 2288 -->
**To verify the content filter:**

**1.** Go to a website with the word *fortinet*, such as www.fortinet.com. The website is blocked and a replacement page displays:

### Rating options

This topic gives examples of the following advanced filter features:

- Allow websites when a rating error occurs on page 2288

- Rate URLs by domain and IP address on page 2289

### Allow websites when a rating error occurs

If you do not have a FortiGuard license, but you have enabled services that need a FortiGuard license (such as FortiGuard filter), then you will get a rating error message.

Use this setting to allow access to websites that return a rating error from the FortiGuard Web Filter service.

**To allow websites with rating errors in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *Rating Options* section, enable *Allow websites when a rating error occurs*. **3.** Click *OK*.

<!-- page 2289 -->

**To allow websites with rating errors in the CLI:**

```
config webfilter profile
    edit "webfilter"
        config ftgd-wf
            set options error-allow
        end
    next
end
```

### Rate URLs by domain and IP address

If you enable this setting, in addition to only sending domain information to FortiGuard for rating, the FortiGate always sends both the URL domain name and the TCP/IP packet's IP address (except for private IP addresses) to FortiGuard for the rating.

The FortiGuard server might return a different category of IP address and URL domain. If they are different, the FortiGate uses the rating weight of the IP address or domain name to determine the rating result and decision. This rating weight is hard-coded in FortiOS.

For example, if we use a spoof IP of Google as www.irs.gov, the FortiGate will send both the IP address and domain name to FortiGuard to get the rating. We get two different ratings: one is the search engine and portals that belong to the Google IP, the second is the government and legal organizations that belongs to www.irs.gov. Because the search engine and portals rating has a higher weight than government and legal organizations, the traffic is rated as search engine and portals.

**To rate URLs by domain and IP address in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *Rating Options* section, enable *Rate URLs by domain and IP address*. **3.** Click *OK*.

**To rate URLs by domain and IP address in the CLI:**

```
config webfilter profile
    edit "webfilter"
        config ftgd-wf
            set options rate-server-ip
        end
    next
end
```

### Proxy options

This topic gives examples of the following advanced filter features:

- Restrict Google account usage to specific domains on page 2290

- HTTP POST action on page 2290

- Remove Java applets, ActiveX, and cookies on page 2291

<!-- page 2290 -->

These advanced filters are only available in proxy-based inspection mode.

### Restrict Google account usage to specific domains

Use this setting to block access to certain Google accounts and services, while allowing access to accounts with domains in the exception list.

**To enable Google account restriction:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *Proxy Options* section, enable *Restrict Google account usage to specific domains*. **3.** Click the *+* and enter the domains that Google can access, such as www.fortinet.com.

**4.** Click *OK*.

When you try to use Google services like Gmail, only traffic from the domain of www.fortinet.com can go through. Traffic from other domains is blocked.

### HTTP POST action

Use this setting to select the action to take with HTTP POST traffic. HTTP POST is the command used by the browser when you send information, such as a completed form or a file you are uploading to a web server. The action options are allow or block. The default is allow.

**To configure HTTP POST in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. **2.** In the *Proxy Options* section, for *HTTP POST Action*, select *Allow* or *Block*. **3.** Click *OK*.

**To configure HTTP POST in the CLI:**

```
config webfilter profile
    edit "webfilter"
        set post-action {normal | block}
        config ftgd-wf
            unset options
        end
    next
end
```

<!-- page 2291 -->
### Remove Java applets, ActiveX, and cookies

Web filter profiles have settings to filter Java applets, ActiveX, and cookies from web traffic. Note that if these filters are enabled, websites using Java applets, ActiveX, and cookies might not function properly.

**To enable these filters in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*, or edit an existing profile. and go to the *Proxy* *Options* section. **2.** In the *Proxy Options* section, enabled the filters you want to use: *Remove Java Applets*, *Remove ActiveX*, or *Remove Cookies*.

**To enable these filters in the CLI:**

```
config webfilter profile
   edit "webfilter"
      set options {activexfilter cookiefilter javafilter}
      config ftgd-wf
         unset options
      end
   next
end
```

## Advanced CLI configuration

This section includes the following:

- Credential phishing prevention on page 2292

- Additional antiphishing settings on page 2294

- Web filter statistics on page 2298

- URL certificate blocklist on page 2299

- Websense Integrated Services Protocol on page 2300

- Inspecting HTTP3 traffic on page 2301

- Warning prompt per domain on page 2302

- Using URL risk-scores in determining policy action on page 2303

<!-- page 2292 -->

### Credential phishing prevention

When credential phishing prevention is enabled, the FortiGate scans for corporate credentials submitted to external websites and compares them to sensitive credentials stored in the corporate domain controller. Based on the configured antiphishing rules in proxy mode web filter profiles, the FortiGate will block the URL or alert the user if the credentials match ones that are stored on the corporate domain controller.

- The corporate domain controller must be configured in the `domain controller`.

- For FortiGate to retrieve the domain information, the user needs to grant Replicating Directory Changes permissions in the Domain Controller (DC). See How to grant the "Replicating Directory Changes" permission for the Microsoft Metadirectory Services ADMA service account for more information.

- Credentials can be matched based on sAMAccountName, user principal name (UPN), or down-level logon name.

- The antiphishing profile defines the corporate domain controller, antiphishing check option, default action if no rules match, antiphishing status, and so on.

- Inspection entries in the profile define what action occurs when the submission request matches the specified FortiGuard categories.

- The profile scans for predefined and custom username and password fields in the HTTP request, such as `username`, `auth`, and `password`. You can evaluate custom fields by configuring custom patterns.

- The URL filter defines individual URLs that the antiphish action (block or log) is applied to when the URL submission request matches.

Web-based URL filter actions and FortiGuard category-based filtering have higher priority than antiphishing URL filter actions and FortiGuard filtering:

- If a request is blocked by the web-based URL filter or FortiGuard filter, there is no further antiphishing scanning. Antiphishing scanning only happens after the web-based URL filtes and FortiGuard filters allow the traffic. If a submission matches an entry in the URL filter table that has an antiphishing

-  action, the defined action is taken. No further FortiGuard category-based rules are applied.

- Like firewall rules, the URL filter table and Fortiguard category-based antiphishing rules use a top-down priority. The rule that matches first is the one that is used.

In this example, URLs that match FortiGuard category 37 (social networking) will be blocked and other categories will be logged.

**To configure credential phishing prevention:**

**1.** Configure the corporate domain controller:

```
  config user domain-controller
     edit "win2016"
         set hostname "win2016"
         set domain-name "corpserver.local"
         set username "Administrator"
         set password **********
         set ip <server_ip>
    next
end
```

<!-- page 2293 -->
The `hostname` and the `domain-name` are case sensitive.

**2.** Configure the antiphishing profile, which includes the FortiGuard category rule:

```
config webfilter profile
    edit <profile-name>
        set feature-set proxy
        ...
        config web
            ...
        end
        config antiphish
            set status enable
            set domain-controller "win2016"
            set default-action block
            set check-uri enable
            set check-basic-auth enable
            set max-body-len 65536
            config inspection-entries
                edit "inspect-37"
                    set fortiguard-category 37
                    set action block
                next
                edit "inspect-others"
                    set fortiguard-category all
                    set action log
                next
            end
            config custom-patterns
                edit "customer-name"
                    set category username
                next
                edit "customer-passwd"
                   set category password
                next
            end
        end
        ...
        set web-antiphishing-log enable
    next
end
```

- `check-uri` enables support for scanning HTTP GET URI parameters.

- `check-basic-auth` enables support for scanning the HTTP basic authentication field. **3.** Configure the URL filter to scan specific URLs.

<!-- page 2294 -->

The antiphish action is added to the URL filter table entry, and the URL filter is applied to the web filter profile:

```
config webfilter urlfilter
    edit 1
        set name "antiphish-table"
        config entries
            edit 1
                set url "www.example.com"
                set type simple
                set antiphish-action block
                set status enable
                set referrer-host ''
            next
        end
    next
end
config webfilter profile
    edit "<profile-name>"
        config web
            set urlfilter-table 1
        end
        ...
    next
end
```

**4.** Optionally, define custom patterns to scan fields other than the built-in username and password keywords:

```
config webfilter profile
    edit "<profile-name>"
        config custom-patterns
                edit "customer-name"
                    set category username
                next
                edit "customer-passwd"
                   set category password
                next
            end
        end
    next
end
```

### Additional antiphishing settings

The following settings are available for antiphishing:

- Enable DNS service lookup in the domain controller so that the domain controller IP does not need to be configured. The DNS server will resolve the domain controller IP.

- Specify a source IP or port for the fetching domain controller.

- Use an LDAP server as a credential source (only the OpenLDAP server is supported).

- Block or log valid usernames regardless of password match.

<!-- page 2295 -->

- Use literal custom patterns type for username and password.

- Active Directory Lightweight Directory Services (AD LDS) support

### Configuration examples

**To enable DNS service lookup:**

```
config user domain-controller
    edit "win2016"
        set ad-mode ds
        set dns-srv-lookup enable
        set hostname "win2016"
        set username "replicate"
        set password **********
        set domain-name "SMB2016.LAB"
    next
end
```

**To specify the source IP and port for the fetching domain controller:**

```
config user domain-controller
    edit "win2016"
        set ad-mode ds
        set hostname "win2016"
        set username "replicate"
        set password **********
        set ip-address 172.18.52.188
        set source-ip-address 172.16.100.1
        set source-port 2000
        set domain-name "SMB2016.LAB"
    next
end
```

**To use an LDAP server as a credential store:**

**1.** Configure the LDAP server:

```
config user ldap
    edit "openldap"
        set server "172.18.60.214"
        set cnid "cn"
        set dn "dc=qafsso,dc=com"
        set type regular
        set username "cn=Manager,dc=qafsso,dc=com"
        set password **********
        set antiphish enable
        set password-attr "userPassword"
    next
end
```

<!-- page 2296 -->
**2.** Configure the web filter profile:

```
config webfilter profile
    edit "webfilter"
        set feature-set proxy
        config ftgd-wf
            unset options
            config filters
                edit 1
                    set action block
                next
            end
        end
        config antiphish
            set status enable
            config inspection-entries
                edit "cat34"
                    set fortiguard-category 34
                    set action block
                next
            end
            set authentication ldap
            set ldap "openldap"
        end
        set log-all-url enable
    next
end
```

**To configure username-only credential matching:**

```
config webfilter profile
    edit "webfilter"
        set feature-set proxy
        config ftgd-wf
            unset options
            ...
        end
        config antiphish
            set status enable
            set check-username-only enable
            config inspection-entries
                edit "cat34"
                    set fortiguard-category 34
                    set action block
                next
            end
            set domain-controller "win2016"
        end
        set log-all-url enable
    next
end
```

<!-- page 2297 -->
**To configure different custom pattern types for usernames and passwords:**

```
config webfilter profile
    edit "webfilter"
        set feature-set proxy
        config ftgd-wf
            unset options
            ...
        end
        config antiphish
            set status enable
            config inspection-entries
                edit "cat34"
                    set fortiguard-category 34
                    set action block
                next
            end
            config custom-patterns
                edit "qwer"
                    set type literal
                next
                edit "[0-6]Dat*"
                next
                edit "dauw9"
                    set category password
                    set type literal
                next
                edit "[0-5]foo[1-4]"
                    set category password
                next
            end
            set domain-controller "win2016"
        end
        set log-all-url enable
    next
end
```

In this example, the `qwer` and `dauw9` entries use the literal type, while `[0-6]Dat*` and `[0-5]foo[1-4]` use the default regex type.

**To configure Active Directory in LDS mode:**

```
config user domain-controller
    edit "win2016adlds"
        set hostname "win2016adlds"
        set username "foo"
        set password **********
        set ip-address 192.168.10.9
        set domain-name "adlds.local"
        set ad-mode lds
        set adlds-dn "CN=adlds1part1,DC=ADLDS,DC=COM"
        set adlds-ip-address 192.168.10.9
        set adlds-port 3890
    next
end
```

<!-- page 2298 -->
### Web filter statistics

FortiOS provides diagnostics commands to view web filter statistics reports, which are either proxy-based or flow-based. The commands are available in both VDOM and global command lines.

### Proxy-based web filter statistics report

Use the `diagnose wad filter vd {<VDOM> | global}` command to filter for per-VDOM or global statistics reports.

In the following example, there are two VDOMs (root and vdom1) using proxy-based policies that have web filter profiles enabled.

**To view per-VDOM statistics reports:**

```
(global) # diagnose wad filter vd root
Drop_unknown_session is enabled.
(global) # diagnose wad stats filter list
filtering of vdom root
  dlp
               = 0
  content-type = 0
  urls:
    examined = 6
    allowed = 3
    blocked = 0
    logged = 0
    overridden = 0
(global) # diagnose wad filter vd vdom1
(global) # diagnose wad stats filter list
filtering of vdom vdom1
  dlp
               = 0
  content-type = 0
  urls:
    examined = 13
    allowed = 2
    blocked = 9
    logged = 8
    overridden = 0
(global) # diagnose wad filter vd ALL
(global) # diagnose wad stats filter list
filtering of all accessible vdoms
  dlp
               = 0
  content-type = 0
  urls:
    examined = 19
    allowed = 5
    blocked = 9
    logged = 8
    overridden = 0
```

<!-- page 2299 -->
### Flow-based web filter statistics report

Use the `diagnose webfilter stats list {<VDOM> | global}` command to check the flow-based web filter statistics.

In the following example, the VDOM is using flow-based policies that have web filter profiles enabled.

**To view web filter statistics:**

```
# diagnose webfilter stats list root
Proxy/flow URL filter stats:
request:
           9474
blocked:
           8606
allowed:
           868
overridden:0
logged:
           8606
pending:
           0
```

### URL certificate blocklist

As increasing numbers of malware have started to use SSL to attempt to bypass IPS, maintaining a fingerprint-based certificate blocklist is useful to block botnet communication that relies on SSL.

This feature adds a dynamic package that is distributed by FortiGuard and is part of the Web Filtering service. It is enabled by default for SSL/SSH profiles, and can be configured using the following CLI commands:

```
config vdom
    edit <vdom>
        config firewall ssl-ssh-profile
            edit "certificate-inspection"
                set block-blocklisted-certificates enable
            next
            edit "deep-inspection"
                set block-blocklisted-certificates enable
            next
        end
    next
end
```

<!-- page 2300 -->
### Websense Integrated Services Protocol

Websense Integrated Services Protocol (WISP) is supported on the FortGate, which allows the firewall to send traffic to the third-party web filtering service for rating and approval checking.

When WISP is enabled, the FortiGate maintains a pool of TCP connections to the WISP server. The TCP connections are used to forward HTTP request information and log information to the WISP server and receive policy decisions.

When a WISP server is used in a web filter profile, in flow or proxy mode, the following web filter scanning priority sequence is used:

**1.** Local URL filter **2.** Websense web filtering service **3.** FortiGuard web filtering service

The following example uses a WISP server configured in a flow mode web filter profile.

**To use a WISP server in flow mode:**

**1.** Configure the WISP servers:

```
config web-proxy wisp
    edit "wisp1"
        set server-ip 10.2.3.4
    next
    edit "wisp2"
        set server-ip 10.2.3.5
    next
    edit "wisp3"
        set server-ip 192.168.1.2
    next
    edit "wisp4"
        set server-ip 192.168.3.4
    next
end
```

**2.** Configure the web filter profile:

```
config webfilter profile
    edit "webfilter_flowbase"
        set feature-set flow
        config ftgd-wf
            unset options
            config filters
                edit 64
                    set category 64
                    set action block
                next
            end
        end
        set wisp enable
        set wisp-servers "wisp1" "wisp2"
        set wisp-algorithm {primary-secondary | round-robin | auto-learning}
        set log-all-url enable
    next
end
```

<!-- page 2301 -->
### Inspecting HTTP3 traffic

HTTP/3 traffic can be inspected on the FortiGate in flow mode inspection.

When using Chrome, the browser may switch the HTTP/3 connection to HTTP/2 when deep inspection is applied, due to its sensitivity to delays caused by deep inspection.

### Example

In this example, a web filter profile is created to block the words *Welcome to aioquic*, which appear in a website that uses HTTP/3.

**To block content in HTTP/3 traffic:**

**1.** Configure the web filter banned word table:

```
config webfilter content
    edit 1
        set name "aioquic"
        config entries
            edit "Welcome to aioquic"
                set status enable
            next
        end
    next
end
```

**2.** Apply the banned word table in the web filter profile:

```
config webfilter profile
    edit "flow-webfilter"
        config web
            set bword-table 1
        end
        config ftgd-wf
            unset options
        end
    next
end
```

<!-- page 2302 -->
**3.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set utm-status enable
        set ssl-ssh-profile "deep-inspection"
        set webfilter-profile "flow-webfilter"
        set logtraffic all
        set nat enable
    next
end
```

**4.** Access the website using a supported HTTP/3 client, such as Chrome or Firefox. The website is blocked by the FortiGate.

### Warning prompt per domain

When you are configuring web filter profiles and setting the action to warn for a web filter category, the default action is to allow access to that category for the configured time. See Web profile override on page 2685.

Alternatively, the CLI may be used to set the presentation of a warning prompt for individual domains within a given category. By requiring users to acknowledge the desire to proceed on each domain within a category, subsequent visits to domains in the same category within the warn-duration provide the same experience as the initial domain. They are not transparently allowed and maintain a consistent experience for the category.

This feature requires deep inspection. Using certificate inspection is not supported and will provide inconsistent results and logs.

<!-- page 2303 -->

**To configure a warning prompt:**

```
config webfilter profile
    edit <web_filter_name>
        config ftgd-wf
            config filters
                edit <filter_id>
                    set category <category_id>
                    set action warning
                    set warning-prompt per-domain
                next
            end
        end
    next
end
```

### Using URL risk-scores in determining policy action

Risk level ratings can be added to the FortiGuard URL rating service. A FortiGate can query the rating service to retrieve the risk score for a URL. This risk score rates the likelihood that a website has malicious intent. It combines the results of machine learning models and human analysis together to predict how likely a given URL is malicious.

The risk score returned from FortiGuard is a value from 0-100, where:

| **Risk Score** | **Risk Level** | **Description** |
|---|---|---|
| 91-100 | High | Strong confidence of malicious intent. |
| 71-90 | Suspicious | Medium confidence of malicious intent. |
| 51-70 | Moderate | Generally benign with a potential risk of attack. |
| 21-50 | Low | Low predictive risk of attack. |
| 1-20 | Trustworthy | Very low predictive risk of attack. |
| 0 | Unrated | The URL does not exist in FortiGuard DB or the risk score of the URL is unknown. |

The FortiGate can utilize this risk score and risk level in two different ways.

**1.** In a web filter profile, a risk level can be associated with the action *Block* or *Monitor*. When traffic hits a policy with the web filter profile applied, the URL will be used to query the FortiGuard URL rating service. If the risk score matches a level defined in the profile, the action is taken on that website.

The firewall policy must use proxy-based inspection. Either certificate or deep inspection will work with this feature.

**2.** In an explicit or transparent web proxy, a proxy-policy can be configured with a risk level. The risk level becomes a matching criteria for the policy.

<!-- page 2304 -->

Furthermore, the risk score range associated with each predefined level above cannot be modified on the FortiGate. However, new risk levels can be created with a custom range. These risk levels can be used within a web filter profile or within a proxy-policy.

### Tie-breaker

In a web filter profile, when both risk level and web filter category are used, the action for the matched risk level will be ranked against the action for the matched web category.

Actions have the following weight order:

**1.** Block **2.** Warning (Authenticate) **3.** Monitor **4.** Allow

When the action resulting from the risk level query and web filter category query return different actions, the action higher in the weight order will be performed. For example, a block and a warning action will result in the page being blocked.

When the actions returned are the same, then that action will be applied, and the replacement message and UTM log will indicate the decision was made by web filter category check.

Finally, if multiple risk levels are matched within a web filter profile, the action that has the higher weight will be applied.

### Risk score override

A risk score can be overridden by a local risk-score override value. This override applies to a single URL specified in the object name.

### CLI Syntax

The follow CLI syntax are included for introducing URL risk-scores to determine policy action:

- Risk level configuration in a web filter profile:

```
config webfilter profile
    edit <name>
        set feature-set proxy
        config ftgd-wf
            unset options
            config risk
                edit <id>
                    set risk-level <pre-defined or custom level>
                    set action {block | monitor}
                    set log {enable | disable}
                next
            end
        end
    next
end
```

<!-- page 2305 -->
- Built-in read-only web filter local FortiGuard risk-level definition:

```
config webfilter ftgd-risk-level
    edit "high"
        set high 100
        set low 91
    next
    edit "suspicious"
        set high 90
        set low 71
    next
    edit "moderate"
        set high 70
        set low 51
    next
    edit "low"
        set high 50
        set low 21
    next
    edit "trustworthy"
        set high 20
        set low 1
    next
    edit "unrated"
        set high 0
        set low 0
    next
end
```

- Custom user-defined web filter local FortiGuard risk-level:

```
config webfilter ftgd-risk-level
    edit <name>
        set high <score>
        set low <score>
    next
end
```

- Web filter local FortiGuard risk-score override:

```
config webfilter ftgd-local-risk
    edit <url>
        set status {enable | disable}
        set comment <string>
        set risk-score <score>
    next
end
```

- Applying risk-level to proxy-policy match:

```
config firewall proxy-policy
    edit <id>
        set url-risk <pre-defined or custom level>
    next
end
```

<!-- page 2306 -->
### Examples

The following examples demonstrate applying risk levels in different scenarios.

Two demo URLs are used for the examples:

| **Demo URL** | **Risk score** | **Default risk level** |
|---|---|---|
| www.example.com | 58 | Moderate |
| www.httpbin.org | 46 | Low |

In the web filter examples, the profile is applied to a firewall policy that utilizes proxy-based inspection and deep inspection.

**Example 1: Applying the action block to the moderate risk level**

**To apply the action block to the moderate risk level:**

```
config webfilter profile
    edit "webfilter"
        set feature-set proxy
        config ftgd-wf
            unset options
            config risk
                edit 1
                    set risk-level "moderate"
                    set action block
                next
            end
        end
    next
end
config firewall policy
    edit 1
        set name "WF"
        set srcintf "port2"
        set dstintf "port1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set utm-status enable
        set inspection-mode proxy
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "protocols"
        set webfilter-profile "webfilter"
        set logtraffic all
        set nat enable
    next
end
```

<!-- page 2307 -->
When a client accesses www.example.com, the URL is blocked.

The following UTM log can be observed from CLI:

```
# execute log filter category utm-webfilter
# execute log display
1: date=2024-11-20 time=09:45:19 eventtime=1732124719100876715 tz="-0800" logid="0316013058"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1
poluuid="717176ae-97e7-51ef-2203-1f0b21e90462" policytype="policy" sessionid=6273
srcip=10.1.100.123 srcport=61545 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="8770b128-97cd-51ef-63d8-082966d66657" dstip=93.184.215.14 dstport=443
dstcountry="Belgium" dstintf="port1" dstintfrole="undefined" dstuuid="8770b128-97cd-51ef-63d8-
082966d66657" proto=6 httpmethod="GET" service="HTTPS" hostname="www.example.com"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH" profile="webfilter"
action="blocked" reqtype="direct" url="https://www.example.com/" sentbyte=4559 rcvdbyte=6070
direction="outgoing" msg="URL belongs to a denied risk-level in policy" ratemethod="domain"
cat=255 urlrisk=58
```

**Example 2: Overriding the URL's FortiGuard risk score with local risk score**

**To override the URL's FortiGuard risk score with local risk score:**

```
config webfilter ftgd-local-risk
    edit "www.example.com"
        set risk-score 30
    next
end
config webfilter profile
    edit "webfilter"
        set feature-set proxy
        config ftgd-wf
            unset options
            config risk
                edit 1
                    set risk-level "moderate"
                    set action block
                next
                edit 2
                    set risk-level "low"
                next
            end
        end
        set log-all-url enable
    next
end
```

<!-- page 2308 -->
The `low` risk-level is added to the web filter profile, with the action monitor.

When a client accesses www.example.com, the URL is allowed.

The following UTM log can be observed from CLI:

```
1: date=2024-11-20 time=11:25:55 eventtime=1732130754321650374 tz="-0800" logid="0317013313"
type="utm" subtype="webfilter" eventtype="ftgd_allow" level="notice" vd="vdom1" policyid=1
poluuid="717176ae-97e7-51ef-2203-1f0b21e90462" policytype="policy" sessionid=7648
srcip=10.1.100.123 srcport=61943 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="8770b128-97cd-51ef-63d8-082966d66657" dstip=93.184.215.14 dstport=443
dstcountry="Belgium" dstintf="port1" dstintfrole="undefined" dstuuid="8770b128-97cd-51ef-63d8-
082966d66657" proto=6 httpmethod="GET" service="HTTPS" hostname="www.example.com"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH" profile="webfilter"
action="passthrough" reqtype="direct" url="https://www.example.com/" sentbyte=3118 rcvdbyte=4927
direction="outgoing" msg="URL belongs to an allowed risk-level in policy" ratemethod="domain"
cat=255 urlrisk=30
```

**Example 3: Applying a user-defined risk level to the web filter profile**

**To apply a user-defined risk level to the web filter profile:**

```
config webfilter ftgd-risk-level
    edit "medium-safety"
        set high 60
        set low 30
    next
end
config webfilter profile
    edit "webfilter"
        set feature-set proxy
        config ftgd-wf
            unset options
            config risk
                edit 1
                    set risk-level "medium-safety"
                    set action block
                next
            end
        end
        set log-all-url enable
    next
end
```

<!-- page 2309 -->
When a client accesses www.example.com, the URL is blocked.

The following UTM log can be observed from CLI:

```
1: date=2024-11-20 time=11:58:46 eventtime=1732132726031604734 tz="-0800" logid="0316013058"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1
poluuid="717176ae-97e7-51ef-2203-1f0b21e90462" policytype="policy" sessionid=8028
srcip=10.1.100.123 srcport=62051 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="8770b128-97cd-51ef-63d8-082966d66657" dstip=93.184.215.14 dstport=443
dstcountry="Belgium" dstintf="port1" dstintfrole="undefined" dstuuid="8770b128-97cd-51ef-63d8-
082966d66657" proto=6 httpmethod="GET" service="HTTPS" hostname="www.example.com"
agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KH" profile="webfilter"
action="blocked" reqtype="direct" url="https://www.example.com/" sentbyte=2962 rcvdbyte=4927
direction="outgoing" msg="URL belongs to a denied risk-level in policy" ratemethod="domain"
cat=255 urlrisk=58
```

<!-- page 2310 -->
**Example 4: Matching an explicit web proxy policy by the URL’s risk level**

A proxy-policy is configured to allow URLs that have low risk level.

**To match an explicit web proxy policy by the URL’s risk level:**

```
config firewall proxy-policy
    edit 1
        set name "Test"
        set proxy explicit-web
        set dstintf "port1"
        set srcaddr "all"
        set dstaddr "all"
        set url-risk "low"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set ssl-ssh-profile "protocols"
        set log-http-transaction enable
    next
end
```

When a client accesses www.httpbin.org, the URL is allowed.

Traffic log indicates the traffic matched proxy-policy 1:

```
# execute log filter category traffic
# execute log display
2: date=2024-11-20 time=14:14:43 eventtime=1732140883609560183 tz="-0800" logid="0006000026"
type="traffic" subtype="http-transaction" level="notice" vd="vdom1" srcip=10.1.100.123
srcport=64445 dstip=52.20.148.183 dstport=443 sessionid=1798921931 transid=150995356
action="accept" policyid=1 policytype="proxy-policy" poluuid="7b6afd8e-a78b-51ef-0ae5-
5ddbd0defd25" url="https://www.httpbin.org/" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)
AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36" appcat="unscanned"
duration=1 reqlength=474 resplength=9751 rcvdbyte=15379 sentbyte=2809 scheme="https"
hostname="www.httpbin.org" resptype="normal" httpmethod="GET" statuscode="200" reqtime=1732140882
resptime=1732140883 respfinishtime=1732140883
```

When a client accesses www.example.com, no proxy policy is matched. The URL is blocked.

<!-- page 2311 -->

Traffic log indicates the traffic is denied:

```
2: date=2024-11-20 time=14:19:17 eventtime=1732141157742504064 tz="-0800" logid="0000000013"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.123 srcport=64593
srcintf="port2" srcintfrole="undefined" dstip=93.184.215.14 dstport=443 dstintf="port1"
dstintfrole="undefined" srccountry="Reserved" dstcountry="Belgium" sessionid=1798922057 proto=6
action="deny" policyid=0 policytype="proxy-policy" service="HTTPS" trandisp="noop"
url="https://www.example.com/" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36
(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36" appcat="unscanned" duration=0 sentbyte=222
rcvdbyte=0 sentpkt=0 rcvdpkt=0 crscore=30 craction=131072 crlevel="high" msg="Traffic denied
because of explicit proxy policy"
```

## Configuration examples

This section includes the following configuration examples:

- Configuring web filter profiles with Hebrew domain names on page 2311

- Configuring web filter profiles to block cryptocurrency on page 2316

- Configuring web filter to exempt URLs from other security profiles on page 2318

### Configuring web filter profiles with Hebrew domain names

The domain name URLs in web filter profiles can be configured with non-ASCII characters, such as in Hebrew. Any configured domain name in non-ASCII characters is encoded into Punycode format, then the domain name in Punycode format is used to match the domain name in the HTTP request for URL filtering purposes.

In the following example, a Hebrew URL (איגוד`-`האינטרנט`.`ישראל) is blocked in by a static URL filter. The URL translates to:

- `xn----zhcbgfhe2aacg8fb5i.xn--4dbrk0ce` in Punycode

- `en.isoc.org.il` in English

**To configure the web filter profile in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*. **2.** Enter a profile *Name*. **3.** In the *Static URL Filter* section, enable *URL Filter* and click *Create New*. **4.** Enter the Hebrew URL and set the *Action* to *Block*. The URL can be entered in Hebrew.

<!-- page 2312 -->

**5.** Click *OK* to save the filter. The URL appears in Hebrew in the URL filter table.

**6.** Click *OK* to save the web filter profile. **7.** Edit the web filter profile. The URL in the table has been converted by the FortiGate into Punycode.

In the CLI, Punycode must be used to configure the Hebrew URL.

**To configure the web filter profile in the CLI:**

```
config webfilter urlfilter
    edit 1
        set name "Auto-webfilter-urlfilter_0wedo5f1c"
        config entries
            edit 1
                set url "xn----zhcbgfhe2aacg8fb5i.xn--4dbrk0ce"
                set action block
            next
        end
    next
end
```

<!-- page 2313 -->
**To verify the configuration:**

**1.** From a client, access the Hebrew URL over HTTPS. The website is blocked by the FortiGate. **2.** The content of the replacement message displayed in the browser depends on the inspection mode.

- In flow mode (current configuration), the URL is displayed in Hebrew.

- In proxy mode, the URL is displayed in Punycode.

**To verify the logs:**

**1.** Go to *Log & Report > Security Events* and select the *Web Filter* card. **2.** Select a log and click *Details*. The format of the *Hostname* and *URL* fields depends on the inspection mode.

<!-- page 2314 -->

- In flow mode, the *Hostname* is displayed in Punycode with Hebrew in parentheses. The *URL* is displayed Punycode.

When the log file is downloaded, the hostname in the raw file cannot be displayed. Paste the log into a text editor (such as Word or Notepad) to view the URL in Hebrew.

```
# execute log display
2 logs found.
2 logs returned.
1: date=2023-03-20 time=09:43:57 eventtime=1679330638045179264 tz="-0700"
logid="0315012544" type="utm" subtype="webfilter" eventtype="urlfilter" level="warning"
vd="vdom1" urlfilteridx=10 urlfilterlist="Hebrew-url" policyid=1 poluuid="d0c84854-c736-
51ed-d761-71527ca0b446" policytype="policy" sessionid=6987 srcip=10.1.100.125
srcport=54542 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="4074dca4-c736-51ed-0e0e-7a6b5ec6b7b9" dstip=172.67.148.48 dstport=443
dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="4074dca4-c736-
```

`51ed-0e0e-7a6b5ec6b7b9" proto=6 httpmethod="GET" service="HTTPS" hostname="`**איגוד**`-` **האינטרנט**`.`**ישראל**`" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36`

```
(KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36" profile="webfilter_flowbase"
```

`action="blocked" reqtype="referral" url="https://`איגוד`-`האינטרנט`.`ישראל`/favicon.ico"`

```
referralurl="https://xn----zhcbgfhe2aacg8fb5i.xn--4dbrk0ce/" sentbyte=496 rcvdbyte=0
direction="outgoing" urlsource="Local URLfilter Block" msg="URL was blocked because it is
in the URL filter list" crscore=30 craction=8 crlevel="high"
2: date=2023-03-20 time=09:43:57 eventtime=1679330637755477060 tz="-0700"
logid="0315012544" type="utm" subtype="webfilter" eventtype="urlfilter" level="warning"
vd="vdom1" urlfilteridx=10 urlfilterlist="Hebrew-url" policyid=1 poluuid="d0c84854-c736-
51ed-d761-71527ca0b446" policytype="policy" sessionid=6982 srcip=10.1.100.125
srcport=54540 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="4074dca4-c736-51ed-0e0e-7a6b5ec6b7b9" dstip=172.67.148.48 dstport=443
dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="4074dca4-c736-
```

`51ed-0e0e-7a6b5ec6b7b9" proto=6 httpmethod="GET" service="HTTPS" hostname="`**איגוד**`-` **האינטרנט**`.`**ישראל**`" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36`

```
(KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36" profile="webfilter_flowbase"
```

`action="blocked" reqtype="direct" url="https://`איגוד`-`האינטרנט`.`ישראל`/" sentbyte=546`

<!-- page 2315 -->

```
rcvdbyte=0 direction="outgoing" urlsource="Local URLfilter Block" msg="URL was blocked
because it is in the URL filter list" crscore=30 craction=8 crlevel="high"
```

- In proxy mode, the *Hostname* is displayed in Hebrew with Punycode in parentheses. The *URL* is displayed Punycode.

When the log file is downloaded, the hostname in the raw file is displayed in Punycode.

```
# execute log display
2 logs found.
2 logs returned.
1: date=2023-03-20 time=09:38:44 eventtime=1679330324572766407 tz="-0700"
logid="0315012544" type="utm" subtype="webfilter" eventtype="urlfilter" level="warning"
vd="vdom1" urlfilteridx=1 urlfilterlist="Hebrew-url" policyid=1 poluuid="d0c84854-c736-
51ed-d761-71527ca0b446" policytype="policy" sessionid=6782 srcip=10.1.100.125
srcport=50527 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="4074dca4-c736-51ed-0e0e-7a6b5ec6b7b9" dstip=104.21.55.132 dstport=443
dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="4074dca4-c736-
51ed-0e0e-7a6b5ec6b7b9" proto=6 httpmethod="GET" service="HTTPS" hostname="xn----
zhcbgfhe2aacg8fb5i.xn--4dbrk0ce" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)
AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36" profile="webfilter"
action="blocked" reqtype="referral" url="https://xn----zhcbgfhe2aacg8fb5i.xn--
4dbrk0ce/favicon.ico" referralurl="https://xn----zhcbgfhe2aacg8fb5i.xn--4dbrk0ce/"
sentbyte=1402 rcvdbyte=5473 direction="outgoing" urlsource="Local URLfilter Block"
msg="URL was blocked because it is in the URL filter list" crscore=30 craction=8
crlevel="high"
2: date=2023-03-20 time=09:38:44 eventtime=1679330324438504542 tz="-0700"
logid="0315012544" type="utm" subtype="webfilter" eventtype="urlfilter" level="warning"
vd="vdom1" urlfilteridx=1 urlfilterlist="Hebrew-url" policyid=1 poluuid="d0c84854-c736-
51ed-d761-71527ca0b446" policytype="policy" sessionid=6782 srcip=10.1.100.125
srcport=50527 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="4074dca4-c736-51ed-0e0e-7a6b5ec6b7b9" dstip=104.21.55.132 dstport=443
dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="4074dca4-c736-
51ed-0e0e-7a6b5ec6b7b9" proto=6 httpmethod="GET" service="HTTPS" hostname="xn----
zhcbgfhe2aacg8fb5i.xn--4dbrk0ce" agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)
AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36" profile="webfilter"
action="blocked" reqtype="direct" url="https://xn----zhcbgfhe2aacg8fb5i.xn--4dbrk0ce/"
sentbyte=1171 rcvdbyte=4930 direction="outgoing" urlsource="Local URLfilter Block"
msg="URL was blocked because it is in the URL filter list" crscore=30 craction=8
crlevel="high"
```

<!-- page 2316 -->
If a FortiGuard category-based filter is configured in a web filter profile, the same behavior for replacement messages and logs applies based on the inspection mode.

### Configuring web filter profiles to block cryptocurrency

The following FortiGuard web filter category is available:

- Cryptocurrency (category 101): sites that specialize in digital or virtual currencies that are secured by cryptography and operate on decentralized networks.

See also Protecting GenAI access using web filter on page 2172.

**To configure a web filter profile to block the cryptocurrency categories in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*. **2.** Enter a name for the web filter profile. **3.** In the category table, locate the *General Interest - Business* section. Select the *Cryptocurrency* category, and set the *Action* to *Block*.

**4.** Configure the remaining settings as needed. **5.** Click *OK*.

<!-- page 2317 -->

**To configure a web filter profile to block the cryptocurrency category in the CLI:**

```
config webfilter profile
    edit "webfilter"
        set feature-set proxy
        config ftgd-wf
            unset options
            config filters
                edit 101
                    set category 101
                    set action block
                next
                edit 52
                    set category 52
                next
            end
        end
        set log-all-url enable
    next
end
```

**To verify that the categories are blocked:**

**1.** Apply the web filter profile in a firewall policy. **2.** On a device that is connected through the FortiGate and uses the policy, visit the following test URL for the category: **a.** `https://wfurltest.fortiguard.com/wftest/101.html` The browser displays a replacement message that the URL is blocked based on the FortiGuard category.

<!-- page 2318 -->

- Cryptocurrency:

**To verify the web filter logs:**

**1.** In the GUI, go to *Log & Report > Security Events* and click *Web Filter*. **2.** In the CLI, enter the following:

```
# execute log filter category utm-webfilter
# execute log display
1: date=2023-07-12 time=10:39:18 eventtime=1689183557968026063 tz="-0700" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="vdom1" policyid=1
poluuid="996b0a68-2055-51ee-b841-2b3f373c9b37" policytype="policy" sessionid=3258
srcip=10.1.100.31 srcport=35116 srccountry="Reserved" srcintf="port2" srcintfrole="undefined"
srcuuid="124f368a-2055-51ee-c7d6-857ab36dd6cb" dstip=154.52.5.202 dstport=443
dstcountry="United States" dstintf="port1" dstintfrole="undefined" dstuuid="124f368a-2055-
51ee-c7d6-857ab36dd6cb" proto=6 httpmethod="GET" service="HTTPS"
hostname="wfurltest.fortiguard.com" agent="curl/7.68.0" profile="webfilter" action="blocked"
reqtype="direct" url="https://wfurltest.fortiguard.com/wftest/101.html" sentbyte=849
rcvdbyte=3633 direction="outgoing" msg="URL belongs to a denied category in policy"
ratemethod="domain" cat=101 catdesc="Cryptocurrency"
```

### Configuring web filter to exempt URLs from other security profiles

When configuring other security profiles, specific URLs sometimes need to be exempt from the defined rules.

For example, a rule might exist to block all executable files, but an executable file needs to be downloadable from a specific website. In this case, a web filter static URL filter can be used to exempt the specific URL from further processing by the other security profiles.

Static URL filters can be applied to other security profiles as follows:

<!-- page 2319 -->

| **Security profile** | **Proxy support** | **Flow support** |
|---|---|---|
| File filter | Yes | No |
| Antivirus | Yes | Yes |
| Data loss prevention | Yes | Yes |
| Video filter | No | (Proxy only security profile) |

### Example

In this example, a file filter has been configured to block downloads of .exe files and is applied to a firewall policy that has deep inspection enabled.

The file filter has the following settings:

| **Field** | **Value** |
|---|---|
| Name | Block_EXE |
| Feature set | Proxy-based |
| Rule | exe_block |
| Traffic | Both |
| Match Files | Any |
| Action | Block |
| File Types | exe |

See File filter on page 2463 for more information about configuring file filters.

**To configure the web filter exemption in the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*. **2.** Enter a profile *Name*.

<!-- page 2320 -->

**3.** In the *Static URL Filter* section, enable *URL Filter* and click *Create New* in the table. **4.** Enter the URL you need to make an exception for. In this example the *Wildcard* type is used. **5.** Set *Action* to *Exempt* and *Status* to *Enable*.

**6.** Click OK. **7.** Click OK to save the web filter profile. **8.** Enable the web filter profile in the firewall policy that includes the file filter that you need to add the exemption to. See Firewall policy on page 1796 for more information.

**To configure the web filter exemption in the CLI:**

**1.** Configure the URL filter:

```
config webfilter urlfilter
    edit 99
        set name "exempt_URL"
        config entries
            edit 1
                set url "*fortinet.com"
                set type wildcard
            next
        end
    next
end
```

**2.** Configure the web filter profile to use the URL filter:

```
config webfilter profile
    edit "exempt_exe"
        config web
            set urlfilter-table 99
        end
    next
end
```

**3.** Apply the web filter in the firewall policy:

<!-- page 2321 -->

```
config firewall policy
    edit 1
        set webfilter-profile "exempt_exe"
    next
end
```
