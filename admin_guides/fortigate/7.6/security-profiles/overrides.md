---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Security Profiles"
title: "Overrides"
pages: [2674, 2689]
---

# Overrides

<!-- page 2674 -->

Web filter configuration can be separated into profile configuration and profile overrides.

You can also override web filter behavior based on the FortiGuard website categorization:

- Use alternate categories (web rating overrides): this method manually assigns a specific website to a different Fortinet category or a locally-created category.

- Use alternate profiles: configured users or IP addresses can use an alternative web filter profile when attempting to access blocked websites.

Some features of this functionality require a subscription to FortiGuard Web Filtering.

The following topics provide information about web overrides:

- Web rating override on page 2674

- Using local and remote categories on page 2683

- Web profile override on page 2685

## Web rating override

Web rating overrides allow you to apply a category override to a URL. This overrides the original FortiGuard category for the URL with either a different FortiGuard category, a custom local category, or an external feed remote category.

<!-- page 2675 -->

If a URL is in multiple active categories, the order of precedence is local categories, then remote categories, and then FortiGuard categories.

Web rating override requires a FortiGuard license.

This section includes information about override configurations and examples:

- Configuring the category override rule on page 2675

- Sub-category actions on page 2677

- Category override examples on page 2678

### Configuring the category override rule

This topic includes information about configuring following category types:

- FortiGuard category override

- Local category override

- Remote category override

Once you have configured the category override rules, ensure that the override category is active in a web filter profile. See Sub-category actions on page 2677 for more information.

**To create a FortiGuard category override:**

**1.** Go to *Security Profiles > Web Rating Overrides* and click *Create New*. **2.** Configure the following settings:

| *URL* | Enter the URL to override. |
|---|---|
| *Lookup rating* | Select to view any current *Category* and *Sub-Category* ratings. |
| *Comments* | Enter a comment (optional). |
| *Override to* |  |

| *Category* | Select a FortiGuard category, external feed remote category, or a *Custom Category*. |
|---|---|
| *Sub-Category* | Select a sub-category to further define the rating. If *Custom Category* was selected for the *Category*, you can select from a list of categories you created. |

<!-- page 2676 -->

**3.** Click *OK*.

See Example 1: Override a FortiGuard category with another FortiGuard category on page 2678 for a sample configuration.

**To create a custom local category override:**

**1.** Create a custom category : **a.** Go to *Security Profiles > Web Rating Overrides*. **b.** Click *Custom Categories*, then click *Create New*. **c.** Configure the following settings:

| *Name* | Enter a unique name for the category. |
|---|---|
| *Status* | Enable/disable the status of the category. |

**d.** Click *OK*. **2.** Create a web rating override: **a.** Go to *Security Profiles > Web Rating Overrides* and click *Create New*. **b.** Configure the following settings:

| *URL* | Enter the URL to override. |
|---|---|
| *Lookup rating* | Select to view any current *Category* and *Sub-Category* ratings. |
| *Comments* | Enter a comment (optional). |
| *Override to* |  |

| *Category* | Select *Custom Category*. |
|---|---|
| *Sub-Category* | Select the custom category that was just created. |

**c.** Click *OK*. See Example 3: Override a FortiGuard category with a custom local category on page 2682 for a sample configuration.

<!-- page 2677 -->

**To create an external feed remote category override:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, click *FortiGuard Category*. **3.** Enter a name for the external feed. This will also be the name of the remote category. **4.** Enter the *URL of external resource* that contains the list of URLs that will be overridden in this remote category. **5.** Configure the remaining settings as needed, then click *OK*.

See Example 2: Override a FortiGuard category with a remote category on page 2680for a sample configuration.

### Sub-category actions

After configuring category override rules, an override category must be active in a web filter profile for it to take effect. Whether a category is active or not depends on the override method and action:

| **Override method** | **Active category actions** | **Inactive category actions** |
|---|---|---|
| FortiGuard categories | Monitor, Block, Warning, or Authenticate | Allow |
| Local categories | Allow, Monitor, Block, Warning, or Authenticate | Disable* |
| Remote categories | Allow, Monitor, Block, Warning, or Authenticate | Disable* |

*The *Disable* action is only available for local and remote categories by right clicking on the sub-category.

The *Allow* action in the GUI is different for FortiGuard categories compared to local and remote categories.

For local and remote categories, the *Allow* action in the GUI corresponds to the monitor action with logging disabled in the CLI:

```
config webfilter profile
    edit <profile>
        config ftgd-wf
            config filters
                edit 142
                    set category 142
                    set action monitor
                    set log disable
                next
            end
        end
    next
end
```

<!-- page 2678 -->
For FortiGuard categories, the *Allow* action in the GUI corresponds to no entry in the CLI:

The *Internet Radio and TV* sub-category has ID number 75.

```
config webfilter profile
    edit <profile>
        config ftgd-wf
            config filters
            end
        end
    next
end
```

This means that a FortiGuard category with the *Allow* action applied is effectively inactive, as there is no actual action specified in the CLI.

See Category override examples on page 2678 for sample configurations.

### Category override examples

This topic includes examples that overrides the original FortiGuard category:

- Example 1: Override a FortiGuard category with another FortiGuard category on page 2678

- Example 2: Override a FortiGuard category with a remote category on page 2680

- Example 3: Override a FortiGuard category with a custom local category on page 2682

### Example 1: Override a FortiGuard category with another FortiGuard category

In this example, play.google.com is overridden from its original category, Freeware and Software Download (19), to the Advertising category (17). In the web filter profile, the Advertising category is set to *Block* and the Freeware and Software Download category is set to *Allow*.

**To configure a FortiGuard web rating override:**

**1.** Go to *Security Profiles > Web Rating Overrides* and click *Create New*. **2.** Enter the URL: play.google.com. **3.** Optionally, click *Lookup rating* to see what its current rating is. **4.** Set the *Category* and *Sub-Category* to an existing category that is different from the original category.

<!-- page 2679 -->

**5.** Click *OK*.

**To apply the category in a web filter profile:**

**1.** Go to *Security Profiles > Web Filter* and create or edit a web filter profile. See FortiGuard filter on page 2264 for more information. **2.** Enable *FortiGuard category based filter*. **3.** Set the action for the *Advertising* category in the *General Interest - Personal* group to *Block*. **4.** Set the action for the *Freeware and Software Download* category in the *Bandwidth Consuming* group to *Allow*.

**5.** Configure the remaining settings required, then click *OK*.

**To apply the category in firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and create or edit a policy. **2.** Configure the policy fields as required. **3.** Under *Security Profiles*, enable *Web Filter* and select the profile that you just created. **4.** Set *SSL Inspection* to *certificate-inspection* or *deep-inspection*.

<!-- page 2680 -->

**5.** Enable *Log Allowed Traffic*. **6.** Click *OK*.

**To test the filter:**

**1.** From a Workstation behind the firewall, open a browser and browse to play.google.com. The page will be blocked by the category override.

**2.** Go to *Log & Report > Security Events* and select *Web Filter*. **3.** View the log details in the GUI, or download the log file:

```
date=2022-09-21 time=16:43:31 eventtime=1663803811966781540 tz="-0700" logid="0316013056"
type="utm" subtype="webfilter" eventtype="ftgd_blk" level="warning" vd="root" policyid=2
sessionid=891040 srcip=192.168.2.8 srcport=50318 srcintf="port2" srcintfrole="undefined"
dstip=142.251.211.238 dstport=443 dstintf="port1" dstintfrole="undefined" proto=6
service="HTTPS" hostname="play.google.com" profile="FGD-Override-FGD-Flow" action="blocked"
reqtype="direct" url="https://play.google.com/" sentbyte=517 rcvdbyte=0 direction="outgoing"
msg="URL belongs to a denied category in policy" method="domain" cat=17 catdesc="Advertising"
```

### Example 2: Override a FortiGuard category with a remote category

In this example, play.google.com is added to an external URL category list and applied to an external feed. In the web filter profile, the remote category is set to *Allow*, and the original FortiGuard category (Freeware and Software Download) is set to *Block*. Remote categories take precedence over FortiGuard categories, so the override action for the remote category will apply.

Delete the web rating override entry from example 1 for play.google.com before configuring this example.

<!-- page 2681 -->

**To configure a FortiGuard external feed for remote category override:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *External Feeds* section, click *FortiGuard Category*. **3.** Enter a name for the external feed, such as *Custom-Remote-FGD*. This will be the name of the remote category. **4.** Enter the *URL of external resource* that contains the list of URLs that will be overridden to this remote category. This list will contain one entry for play.google.com.

**5.** Configure the remaining settings as needed, then click *OK*.

**To apply the category in a web filter profile:**

**1.** Go to *Security Profiles > Web Filter* and create or edit a web filter profile. See FortiGuard filter on page 2264 for more information. **2.** Enable *FortiGuard category based filter*. **3.** Set the action for the *Custom-Remote-FGD* category in the *Remote Categories* group to *Allow*. **4.** Set the action for the *Freeware and Software Download* category in the *Bandwidth Consuming* group to *Block*. **5.** Configure the remaining settings are required, then click *OK*.

**To apply the category in firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and create or edit a policy. **2.** Configure the policy fields as required. **3.** Under *Security Profiles*, enable *Web Filter* and select the profile that you just created. **4.** Set *SSL Inspection* to *certificate-inspection* or *deep-inspection*. **5.** Enable *Log Allowed Traffic*. **6.** Click *OK*.

**To test the filter:**

**1.** From a Workstation behind the firewall, open a browser and browse to play.google.com. The page will be allowed by the remote category override.

<!-- page 2682 -->

**2.** No logs are recorded because the *Allow* action is selected.

### Example 3: Override a FortiGuard category with a custom local category

In this example, play.google.com is added to a custom local category. that is set to Monitor in the web filter profile. Local custom categories take precedence over both remote and FortiGuard categories, so the override action for the local category will apply.

**To create a custom local category override:**

**1.** Go to *Security Profiles > Web Rating Overrides*. **2.** Click *Custom Categories*, then click *Create New*. **3.** Enter a name for the category, such as *myCustomCategory*, and ensure the *Status* is set to *Enable*. **4.** Click *OK*.

**To create a web rating override for the custom local category:**

**1.** Go to *Security Profiles > Web Rating Overrides* and click *Create New*. **2.** Enter the URL to override. **3.** For *Category*, select *Custom Categories* and for *Sub-Category* select *myCustomCategory*.

**4.** Click *OK*.

**To apply the category in a web filter profile:**

**1.** Go to *Security Profiles > Web Filter* and create or edit a web filter profile. See FortiGuard filter on page 2264 for more information. **2.** Enable *FortiGuard category based filter*. **3.** Set the action for the *myCustomCategory* category in the *LocalCategories* group to *Monitor*. **4.** The other actions can be left as they were at the end of example 2, *Custom-Remote-FGD* set to *Allow* and *Freeware and Software Download* set to *Block*. **5.** Configure the remaining settings are required, then click *OK*.

**To apply the category in firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and create or edit a policy. **2.** Configure the policy fields as required. **3.** Under *Security Profiles*, enable *Web Filter* and select the profile that you just created. **4.** Set *SSL Inspection* to *certificate-inspection* or *deep-inspection*. **5.** Enable *Log Allowed Traffic*.

<!-- page 2683 -->

**6.** Click *OK*.

**To test the filter:**

**1.** From a Workstation behind the firewall, open a browser and browse to play.google.com. The page will be allowed by the local category override. **2.** Go to *Log & Report > Security Events* and select *Web Filter*. **3.** View the log details in the GUI, or download the log file:

```
date=2022-09-21 time=17:17:00 eventtime=1663805820486294353 tz="-0700" logid="0317013312"
type="utm" subtype="webfilter" eventtype="ftgd_allow" level="notice" vd="root" policyid=2
sessionid=893147 srcip=192.168.2.8 srcport=50417 srcintf="port2" srcintfrole="undefined"
dstip=142.251.211.238 dstport=443 dstintf="port1" dstintfrole="undefined" proto=6
service="HTTPS" hostname="play.google.com" profile="FGD-Override-FGD-Flow"
action="passthrough" reqtype="direct" url="https://play.google.com/" sentbyte=517 rcvdbyte=0
direction="outgoing" msg="URL belongs to an allowed category in policy" method="domain"
cat=142 catdesc="myCustomCategory"
```

## Using local and remote categories

For some functions, local and remote FortiGuard categories must be explicitly selected to apply. In SSL/SSH inspection profiles, custom categories must be explicitly selected to be exempt from SSL inspection. In Proxy addresses, custom categories must be explicitly selected as URL categories for them to apply. In both settings, if a URL is in multiple selected categories, the order of precedence is local categories, then remote categories, and then FortiGuard categories.

### SSL/SSH inspection profiles

**To use local and remote categories in an SSL/SSH inspection profile to exempt them from SSL inspection in the GUI:**

**1.** Go to *Security Profiles > SSL/SSH Inspection*. **2.** Create a new profile or edit an existing one. **3.** Ensure that *Inspection method* is *Full SSL Inspection*. **4.** In the *Exempt from SSL Inspection* section, add the local and remote categories to the *Web categories* list .

<!-- page 2684 -->

**5.** Configure the remaining settings as required, then click *OK*.

**To use local and remote categories in an SSL/SSH inspection profile to exempt them from SSL inspection in the CLI:**

```
config vdom
    edit root
        config firewall ssl-ssh-profile
            edit "SSL_Inspection"
                config https
                    set ports 443
                    set status deep-inspection
                end
                ...
                config ssl-exempt
                    edit 1
                        set fortiguard-category 140
                    next
                    edit 2
                        set fortiguard-category 192
                    next
                end
            next
        end
    next
end
```

### Proxy addresses

**To use local and remote categories in a proxy address in the GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Proxy > Address*. **2.** Click *Create new* or edit an existing proxy address. **3.** Set *Type* to *URL Category*. **4.** In the *URL Category*, add the local and remote categories.

**5.** Configure the remaining settings as required, then click *OK*.

<!-- page 2685 -->

**To use local and remote categories in a proxy address in the CLI:**

```
config vdom
    edit root
        config firewall proxy-address
            edit "proxy_override"
                set type category
                set host "all"
                set category 140 192
                set color 23
            next
        end
    next
end
```

## Web profile override

The following profile override methods are available:

- Administrative override

- Allow users to override blocked categories

### Administrative override

Administrators can grant temporary access to sites that are otherwise blocked by a web filter profile. You can grant temporary access to a user, user group, or source IP address. You can set the time limit by selecting a date and time. The default is 15 minutes.

When the administrative web profile override is enabled, a blocked access page or replacement message does not appear, and authentication is not required.

### Scope range

You can choose one of the following scope ranges:

- User: authentication for permission to override is based on whether or not the user is using a specific user account.

- User group: authentication for permission to override is based on whether or not the user account supplied as a credential is a member of the specified user group.

- Source IP: authentication for permission to override is based on the IP address of the computer that was used to authenticate. This would be used for computers that have multiple users. For example, if a user logs on to the computer, engages the override by using their credentials, and then logs off, anyone who logs on with an account on that computer would be using the alternate override web filter profile.

When you enter an IP address in the administrative override method, only individual IP addresses are allowed.

<!-- page 2686 -->

### Differences between IP and identity-based scope

Using the IP scope does not require using an identity-based policy.

When using the administrative override method and IP scope, you might not see a warning message when you change from using the original web filter profile to using the alternate profile. There is no requirement for credentials from the user so, if allowed, the page will just appear in the browser.

### Configuring a web profile administrative override

This example describes how to override the *webfilter* profile with the *webfilter_new* profile.

**To configure web profile administrative override using the GUI:**

**1.** Go to *Security Profiles > Web Profile Overrides* and click *Create New*. **2.** Configure the administrative override: **a.** For *Scope Range*, click *Source IP*. **b.** In the *Source IP* field, enter the IP address for the client computer (*10.1.100.11* in this example). **c.** In the *Original profile* dropdown, select *webfilter*. **d.** In the *New profile* dropdown, select *webfilter_new*. In the *Expires* field, the default 15 minutes appears, which is the desired duration for this example.

**3.** Click *OK*.

**To configure web profile administrative override using the CLI:**

```
config webfilter override
    edit 1
        set status enable
        set scope ip
        set old-profile "webfilter"
        set new-profile "webfilter_new"
        set expires 2021/07/30 10:14:00
        set initiator "admin"
        set ip 10.1.100.11
    next
end
```

<!-- page 2687 -->
### Allow users to override blocked categories

For both override methods, the scope ranges (for specified users, user groups, or IP addresses) allow sites blocked by web filtering profiles to be overridden for a specified length of time.

But there is a difference between the override methods when the users or user group scope ranges are selected. In both cases, you would need to apply the user or user group as source in the firewall policy. With administrative override, if you do not apply the source in the firewall policy, the traffic will not match the override and will be blocked by the original profile. With the *Allow users to override blocked categories* setting, the traffic will also be blocked, but instead of displaying a blocking page, the following message appears:

When you choose the user group scope, once one user overrides, it will affect the other users in the group when they attempt to override. For example, user1 and user2 both belong to the local_user group. Once user1 successfully overrides, this will generate an override entry for the local_user group instead of one specific user. This means that if user2 logs in from another PC, they can override transparently.

### Other features

Besides the scope, there are some other features in *Allow users to override blocked categories*.

### Apply to user groups

Individual users can not be selected. You can select one or more of the user groups recognized by the FortiGate. They can be local to the system or from a third party authentication device, such as an AD server through FSSO.

### Switch duration

Administrative override sets a specified time frame that is always used for that override. The available options are:

- *Predefined*: the value entered is the set duration (length of time in days, hours, or minutes) that the override will be in effect. If the duration variable is set to 15 minutes, the length of the override will always be 15 minutes. The option will be visible in the override message page, but the setting will be grayed out.

- *Ask*: the user has the option to set the override duration once it is engaged. The user can set the duration in terms of days, hours, or minutes.

<!-- page 2688 -->

### Creating a web profile users override

This example describes how to allow users in the *local_group* to override the *webfilter_new* profile.

**To allow users to override blocked categories using the GUI:**

**1.** Go to *Security Profiles > Web Filter* and click *Create New*. **2.** Enter a name for the profile. **3.** Enable *Allow users to override blocked categories*. **4.** Configure the web filter profile: **a.** Click the *Groups that can override* field, and select a group (*local_group* in this example). **b.** Click the *Profile Name* field, and select the *webfilter_new* profile. **c.** For the *Switch applies to* field, click *IP*. **d.** For the *Switch Duration* field, click *Predefined*. The default *15* minutes appears, which is the desired duration for this example. **e.** Configure the rest of the profile as needed.

**5.** Click *OK*.

### Using the ask feature

This option is only available in *Allow users to override blocked categories* is enabled. It configures the message page to have the user choose which scope they want to use. Normally on the message page, the scope options are grayed out and not editable. In the following example, the *Scope* is predefined with *IP*.

When the ask option is enabled (through the *Switch applies to* field in the GUI), the *Scope* dropdown is editable. Users can choose one of the following:

<!-- page 2689 -->

- User

- User group

- IP

*User* and *User Group* are only available when there is a user group in the firewall policy. You must specify a user group as a source in the firewall policy so the scope includes *User* and *User Group*; otherwise, only the IP option will be available.
