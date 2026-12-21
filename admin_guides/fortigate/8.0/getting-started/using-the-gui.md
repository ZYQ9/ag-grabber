---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Getting started"
title: "Using the GUI"
pages: [56, 80]
---

# Using the GUI

<!-- page 56 -->

This section presents an introduction to the graphical user interface (GUI) on your FortiGate.

The following topics are included in this section:

- Connecting using a web browser

- Menus

- Tables

- Entering values

- GUI-based global search

- Loading artifacts from a CDN on page 66

- Accessing additional support resources on page 66

- Command palette on page 67

- Recovering missing graphical components on page 73

- Legal third party disclosure on page 75

For information about using the dashboards, see Dashboard on page 147.

## Connecting using a web browser

In order to connect to the GUI using a web browser, an interface must be configured to allow administrative access over HTTPS or over both HTTPS and HTTP. By default, an interface has already been set up that allows HTTPS access with the IP address 192.168.1.99.

<!-- page 57 -->

Browse to https://192.168.1.99 and enter your username and password. If you have not changed the admin account’s password, use the default user name, `admin`, and leave the password field blank.

The GUI will now display in your browser, and you will be required to provide a password for the administrator account.

**To use a different interface to access the GUI:**

**1.** Go to *Network > Interfaces* and edit the interface you wish to use for access. Take note of its assigned IP address. **2.** In *Administrative Access*, select *HTTPS*, and any other protocol you require. You can also select *HTTP*, although this is not recommended as the connection is insecure. **3.** Click *OK*. **4.** Browse to the IP address using your chosen protocol. The GUI will now be displayed in your browser.

## Menus

If you believe your FortiGate model supports a menu that does not appear in the GUI, go to *System* *> Feature Visibility* and ensure the feature is enabled. For more information, see Feature visibility on page 4435.

The GUI contains the following main menus, which provide access to configuration options for most FortiOS features:

| **Dashboard** | The dashboard displays various widgets and monitors that display important system information and allow you to configure some system options. For more information, see Dashboard on page 147. |
|---|---|
| **Network** | Options for networking, including configuring system interfaces and routing options. For more information, see Network on page 236. |
| **Policy & Objects** | Configure firewall policies, protocol options, and supporting content for policies, including schedules, firewall addresses, and traffic shapers. For more information, see Policy and Objects on page 2108. |
| **Security Profiles** | Configure your FortiGate's security features, including Antivirus, Web Filter, and Application Control. For more information, see Security Profiles on page 2494. |
| **VPN** | Configure options for IPsec and Agentless virtual private networks (VPNs). For more information, see IPsec VPN on page 3144 and Agentless VPN on page 3788. |
| **User & Authentication** | Configure user accounts, groups, and authentication methods, including external authentication and single sign-on (SSO). |
| **WiFi & Switch Controller** | Configure the unit to act as a wireless network controller, managing the wireless Access Point (AP) functionality of FortiWiFi and FortiAP units. On certain FortiGate models, this menu has additional features allowing for FortiSwitch units to be managed by the FortiGate. For more information, see Wireless configuration on page 4139 and Switch Controller on page 4140. |
| **System** | Configure system settings, such as administrators, HA, FortiGuard, and certificates. For more information, see System on page 4159. |
| **Security Fabric** | Access the physical topology, logical topology, automation, and settings of the Fortinet Security Fabric. For more information, see Fortinet Security Fabric on page 4843. |
| **Log & Report** | Configure logging and alert email as well as reports. For more information, see Log and Report on page 5369. |

<!-- page 58 -->

## Tables

Many GUI pages contain tables of information that can be filtered and customized to display specific information in a specific way. Some tables allow content to be edited directly on that table, or rows to be copied and pasted.

### Filters

Filters are used to locate a specific set of information or content in a table. They can be particularly useful for locating specific log entries. The filtering options vary, depending on the type of information in the table.

Depending on the table content, you can apply filters using the filter bar, a column filter, or based on a cell's content. Some tables allow filtering based on regular expressions.

Administrators with read and write access can define filters. Multiple filters can be applied at one time.

**To manually create a filter:**

**1.** Click the add filter button, , in the table search bar. A list of the fields available for filtering is shown. **2.** Select the field to filter by. **3.** Enter the value to filter by, adding modifiers as needed.

<!-- page 59 -->

**4.** Click *Apply*.

**To create a column filter:**

**1.** Click the filter icon on the right side of the column header.

**2.** Choose a filter type from the available options. **3.** Enter the filter text, or select from the available values. **4.** Click *Apply*.

<!-- page 60 -->

**To create a filter based on a cell's content:**

**1.** Right-click a cell in the table. **2.** Select *Filter by [column name]* and configure a filtering option from the menu.

**To remove all filters:**

**1.** Right-click a column header, or click the gear icon on the left side of the header row that appears when hovering the cursor over the headers. **2.** Select *Remove All Filters*.

### Column settings

Columns can be rearranged, resized, and added or removed from tables.

**To add or remove columns:**

**1.** Right-click a column header, or click the gear icon on the left side of the header row that appears when hovering the cursor over the headers.

<!-- page 61 -->

**2.** Select columns to add or remove. **3.** Click *Apply*.

**To rearrange the columns in a table:**

**1.** Click and drag the column header.

**To resize a column:**

**1.** Click and drag the right border of the column header.

**To resize a column to fit its contents:**

**1.** Click filter icon on the right side of the column header and select *Resize to Contents*.

**To resize all of the columns in a table to fit their content:**

**1.** Right-click a column header, or click the gear icon on the left side of the header row that appears when hovering the cursor over the headers. **2.** Click *Best Fit Columns*.

**To reset a table to its default view:**

**1.** Right-click a column header, or click the gear icon on the left side of the header row that appears when hovering the cursor over the headers. **2.** Click *Reset Table*.

<!-- page 62 -->

### Editing objects

In some tables, parts of a configuration can be edited directly in the table. For example, you can add security profiles to an existing firewall policy. For the firewall policy, click the *Security Profiles* cell to display, and then click the edit icon.

### Copying rows

In some tables, rows can be copied and pasted using the right-click menu. For example, a policy can be duplicated.

**To copy a row:**

**1.** Right-click the policy, and select *Copy*.

**2.** Right-click the policy, and select *Paste > Above* or *Paste > Below*.

### Downloading tables

For applicable tables, the content can be downloaded as a CSV or JSON file.

**To download the table contents:**

**1.** Click the gear icon on the left side of the header row that appears when hovering the cursor over the headers.

<!-- page 63 -->

**2.** Select *Export > CSV* or *Export > JSON*. **3.** Choose the program to open the file with, or save the file to the management computer.

## Entering values

Numerous fields in the GUI and CLI require text strings or numbers to be entered when configuring the FortiGate. When entering values in the GUI, you will be prevented from entering invalid characters, and a warning message will be shown explaining what values are not allowed. If invalid values are entered in a CLI command, the setting will be rejected when you apply it.

- Text strings on page 63

- Numbers on page 64

### Text strings

Text strings are used to name entities in the FortiGate configuration. For example, the name of a firewall address, administrator, or interface are all text strings.

The following characters cannot be used in text strings, as they present cross-site scripting (XSS) vulnerabilities:

- `"` - double quotes

- `'` - single quote

- `>` - greater than

- `<` - less than

Most GUI text fields prevent XSS vulnerable characters from being added.

VDOM names and hostnames can only use numbers (0-9), letters (a-z and A-Z), dashes, and underscores.

The `tree` CLI command can be used to view the number of characters allowed in a name field. For example, entering the following commands show that a firewall address name can contain up to 79 characters, while its FQDN can contain 255 characters:

```
# tree firewall address
-- [address] --*name
                        (79)
             |- uuid
             |- subnet
             |- type
             |- route-tag
                                (0,4294967295)
             |- sub-type
             |- clearpass-spt
             |- [macaddr] --*macaddr
                                        (127)
             |- start-ip
             |- end-ip
             |- fqdn
                        (255)
             |- country
                                (2)
             |- wildcard-fqdn
                                (255)
             |- cache-ttl
                                (0,86400)
             |- wildcard
             |- sdn
                        (35)
             |- [fsso-group] --*name
                                        (511)
             |- interface
                                (35)
             |- tenant
                        (35)
             |- organization
                                (35)
             |- epg-name
                                (255)
             |- subnet-name
                                (255)
             |- sdn-tag
                                (15)
             |- policy-group
                                (15)
             |- obj-tag
                                (255)
             |- obj-type
             |- tag-detection-level
                                        (15)
             |- tag-type
                                (63)
             |- dirty
             |- hw-vendor
                                (35)
             |- hw-model
                                (35)
             |- os
                        (35)
             |- sw-version
                                (35)
             |- comment
             |- associated-interface
                                        (35)
             |- color
                        (0,32)
             |- filter
             |- sdn-addr-type
             |- node-ip-only
             |- obj-id
             |- [list] --*ip
                                (35)
                       |- obj-id
                                        (127)
                       +- net-id
                                        (127)
             |- [tagging] --*name
                                        (63)
                          |- category
                                        (63)
                          +- [tags] --*name
                                                (79)
             |- allow-routing
             +- fabric-object
```

<!-- page 64 -->
### Numbers

Numbers are used to set sizes, rates, addresses, port numbers, priorities, and other such numeric values. They can be entered as a series of digits (without commas or spaces), in a dotted decimal format (such as IP addresses), or separated by colons (such as MAC addresses). Most numeric values use base 10 numbers, while some use hexadecimal values.

Most GUI and CLI fields prevent invalid numbers from being entered. The CLI help text includes information about the range of values allowed for applicable settings.

<!-- page 65 -->

## GUI-based global search

The global search option in the GUI allows users to search for keywords appearing in objects and navigation menus to quickly access the object and configuration page. Click the magnifying glass icon in the top-left corner of the banner to access the global search.

The global search includes the following features:

- Keep a history of frequent and recent searches

- Sort results by relevance (by search weight), or alphabetically in increasing or decreasing order

- Search by category

- Search in Security Fabric members (accessed by the Security Fabric members dropdown menu in the banner)

- Search for dashboard widgets and monitors, and preview the widget or go directly to the monitor dashboard if it exists.

### Examples

In this example, searching for the word *ZTNA* yields the following results:

- A ZTNA server, user group, and SAML SSO server that have the *ZTNA* in the *Name* field.

- Various ZTNA tag.

- ZTNA navigation tree items: *Policy & Objects > ZTNA* and *Log & Report > ZTNA Traffic*.

- The FortiView ZTNA Servers dashboard widget.

CMDB objects have a higher search weight (50) than navigation objects (20), so the navigation menus and widgets appears at the bottom of the results when sorting by relevance.

In this example, searching for the address *10.100.88.5* yields the following results:

- Various address objects that have a subnet of 10.100.88.5.

- A Virtual IP/Server object, *EMS*, that has a mapped IP address/range with 10.100.88.5.

<!-- page 66 -->

- Address objects that have IP subnets of 0.0.0.0/0, which the search term falls into.

- Address group objects that contains members addresses that have IP subnets of 0.0.0.0/0.

Sorting by *Relevance* displays address objects that are more closely matched at the top (10.100.88.5), and more loosely matched at the bottom (0.0.0.0).

## Loading artifacts from a CDN

To improve GUI performance, loading static GUI artifacts cached in CDN (content delivery network) servers closer to the user instead of the FortiGate can be enabled. This allows the GUI to load more quickly with less latency for administrators who are accessing the FortiGate remotely. Upon failure, the files fall back to loading from the FortiGate. The CDN is only used after successful administrator logins.

**To configure loading static GUI files from a CDN:**

```
config system global
    set gui-cdn-usage {enable | disable}
end
```

## Accessing additional support resources

Additional support resources can be accessed from the GUI to troubleshoot issues and get the most out of FortiOS. Online guides, FortiOS documentation, and additional support can now be accessed straight from the help menu.

<!-- page 67 -->

**To access support resources:**

**1.** Click *Help* in the top menu. A dropdown menu is displayed.

**2.** Select the support resource you are looking for:

- *Online Guides* lists resources for help documentation and videos.

- *FortiOS <version>* contains release information.

- *Additional Support* contains a link to Fortinet Community and access to download the *FortiCare Debug* *Report*.

## Command palette

The command palette is a keyboard shortcut menu that can be used to quickly navigate to GUI pages, run specific actions like opening the CLI console and restoring a system configuration, and running troubleshooting or debug commands like `get system status` and `show arp table`.

The enhanced global search in the top header menu provides quick command palette access from the GUI and additional keyboard shortcuts.

The following global search functions can be selected from the top header menu or by using keyboard shortcuts:

| **Search function** | **Keyboard** **shortcut** | **Definition** |
|---|---|---|
| **Jump to page** | `ctrl + p` | Quickly navigate to a new GUI page. |
| **Search function** | **Keyboard** **shortcut** | **Definition** |
| **Open** | `ctrl + shift + p` | Open a monitor in a prompt without changing the current GUI page, such as packet capture and the CLI console. |
| **CLI diagnostics** | `ctrl + p` followed by `/` | Run a diagnostic CLI command without the CLI console. Recently used commands are listed first. Once a command has been selected, you can search within the output, copy the output, download an output file, and run the command again. |
| **Search configuration** | `ctrl + /` | Search for and open a specific configuration in the GUI. |

<!-- page 68 -->

**To navigate to a new GUI page using the command palette:**

**1.** Press `ctrl+p` (or `cmd+p` for Mac). The command palette is displayed with available navigation links.

**2.** Enter the required destination, or browse the list for it.

<!-- page 69 -->

**3.** Click on the location to jump to the select GUI page.

**To activate an action using the command palette:**

**1.** Press `ctrl+p` (or `cmd+p` for Mac) and then enter a `>`, or select the *Run command* tab. On supported browsers, `ctrl+shift+p` (or `cmd+shift+p` for Mac) can be used. The command palette is displayed with a runnable command list.

**2.** Enter the command key word, or browse the list for the command.

<!-- page 70 -->

**3.** Click the result, or press `Enter`, to run the action.

**To use the Diagnostics command palette:**

**1.** Press `ctrl+p` (or `cmd+p` for Mac) and then enter a `/`, or select the *Diagnostics* tab.

<!-- page 71 -->

**2.** Enter the command name, or browse the list for the command.

**3.** Click the result, or press `Enter`, to run the command.

**4.** Enter a search string in the search field to search the command output.

<!-- page 72 -->

**5.** Click *Copy to clipboard* to copy the output to the clipboard, or *Download the file* to download the output as a text file. **6.** Click *Run* to run the command again.

**To search for a specific configuration:**

**1.** Select the global search menu.

**2.** Select *Search configuration*.

**3.** Enter the configuration you want and press `Enter`. Suggested results are displayed.

**4.** Enable categories to filter the results.

<!-- page 73 -->

**5.** Select a configuration. The configuration GUI page is displayed.

**6.** Review and edit the configuration as needed.

## Recovering missing graphical components

Errors can sometimes cause the application icons, or other minor graphical components, to no longer show up in the GUI.

For example, in the *FortiView Applications* monitor, the icons could be missing from the *Application* column.

The `diagnose fortiguard-resources update` command can be used to delete cached files and force downloads of the FortiGuard resource, including icons.

| **Command** | **Downloaded resource** |
|---|---|
| `diagnose fortiguard-resources update sprite-map` | Application icon sprite map (CSS & PNG). |
| `diagnose fortiguard-resources update sprite-isdb` | Application icon sprite ISDB (CSS & PNG). |
| `diagnose fortiguard-resources update sprite-casb` | Application icon sprite CASB (CSS & PNG). |
| `diagnose fortiguard-resources update app-info <id>` | Application info for a given ID. |
| `diagnose fortiguard-resources update ips-information <id>` | IPS information for a given ID. |
| `diagnose fortiguard-resources update wf-categories` | Web filter categories. |
| `diagnose fortiguard-resources update app-categories` | Application categories. |
| `diagnose fortiguard-resources update prefix-links` | Prefix links. |
| `diagnose fortiguard-resources update static-links` | Static links. |
| `diagnose fortiguard-resources update fortigate-end-of-` `support` | FortiGate product life cycle information. |
| **Command** | **Downloaded resource** |
| `diagnose fortiguard-resources update fortiswitch-end-of-` `support` | FortiSwitch product life cycle information. |
| `diagnose fortiguard-resources update fortiap-end-of-` `support` | FortiAP product life cycle information. |
| `diagnose fortiguard-resources update fortiextender-end-of-` `support` | FortiExtender product life cycle information. |

<!-- page 74 -->

**To recover missing application icons:**

**1.** Run the update command:

```
# diagnose fortiguard-resources update sprite-isdb
Deleted cached resource file: sprite-isdb.css
Deleted cached resource file: sprite-isdb.png
Deleted cached resource file: sprite_map_front.css
Request URL: "https://globalproductapi.fortinet.net/v1/ref?key=spritemap&f=fos&v=2"
Host "globalproductapi.fortinet.net" resolved to "209.52.38.140"
Performing HTTP request...
Response identified resource location as "https://filestore.fortinet.com/fortiguard/isdb_
logos96/sprite.tar.gz"
Host "filestore.fortinet.com" resolved to "209.52.38.129"
Performing HTTP request...
Successfully downloaded sprite-isdb.css:
  Size: 18142 bytes
  ETag: "5d9814eb50b0a9f8c7b0271e8c5baf39"
  MD5:
        a0474459f96edabbc61bfae9b40a9aec
Successfully downloaded sprite-isdb.png:
  Size: 294937 bytes
  ETag: "5d9814eb50b0a9f8c7b0271e8c5baf39"
  MD5:
        c98ce9dc8d3c2ae174233798f7124937
```

**2.** Refresh the browser window. You might also need to clear your browser cache.

<!-- page 75 -->

## Legal third party disclosure

The GUI includes a *Legal Third Party* panel to provide a searchable and exportable list of all third-party software used in FortiOS, along with their required licenses, license terms, and version information.

**To access and use the third-party software list:**

**1.** Select the *user name > System > Legal Third Party* to open the *Included Third Party Software* list.

**2.** Hover over the License terms field to display additional information about the license terms.

**3.** Click *Export* to export the list in CSV or JSON format.

<!-- page 76 -->

**4.** Click on the third party software name to open that product's information page in your browser.

## Notification center for hardware and operational alerts

A notification center provides hardware and operational alerts. The notification center is accessed from the bell icon in the banner of the GUI and organizes alerts into General and Event Alerts sections. Event alerts are associated with log events, and General alerts are not. For Event Alerts, admins can view logs, use FortiAI to diagnose the event, create automation triggers, dismiss alerts, and choose which types of alerts to show.

### CLI syntax

A command is available to choose which types of alerts to show:

```
config gui-notifications event-alerts
    edit <string>
        set display-alert {enable | disable}
    next
end
```

| **Option** | **Description** |
|---|---|
| `edit <string>` | Name of the event alert notification, for example, `AlertFanFailure`. |
| `display-alert {enable \|` `disable}` | Enable/disable display of the event alert in the notification center in the FortiOS GUI (default = enable). |

The following command is available on the root FortiGate in the Security Fabric:

```
config gui-notifications settings
    set override-sync {enable | disable}
end
```

| **Option** | **Description** |
|---|---|
| `override-sync {enable \|` `disable}` | On the root FortiGate in the Security Fabric, enable/disable overriding GUI event alert notification settings synced from the Security Fabric's root FortiGate (default = disable). |

<!-- page 77 -->

### GUI

**To view the notification center:**

**1.** On the top bar, click the bell icon to display the notification center, which contains the following tabs:

- The *General* tab displays alerts that are not associated with log events:

- The *Event Alerts* tab displays alerts associated with log events:

**2.** For *General* alerts, click the alert to go to the relevant GUI page. For example, click *FortiGate time is out of sync* to go to the *System > Settings* page. **3.** For *Event Alerts*, click the alert to expand it, and click *View logs* to display the *Log & Report > System Events* *> Logs* page.

You can also access the following options:

- Click *Diagnose with FortiAI* to start a chat to help explain and debug the issue.

- Click *Create automation trigger* to go to the *Security Fabric > Automation > Trigger* page. **4.** Click *Dismiss* to dismiss the alert, until it occurs again. Alternately click *Don't show again* to permanently dismiss the alert, even if it occurs again.

**5.** When a GUI page is relevant to an alert, a floating bell icon displays, and you can click the bell icon to view the alert.

<!-- page 78 -->

### Configuration

You can choose which alert notifications display in the notification center in the GUI.

For FortiGates in a Security Fabric, the administrator can enable synchronization of notification settings from root FortiGate to the downstream FortiGates.

**To configure alert notification settings in the GUI:**

**1.** On the top bar, click the bell icon to display the Notification Center, and click the *Event Alerts* tab:

**2.** On the *Event Alerts* tab, click the *Settings* icon to display the *Event Alert Notification Settings* pane. **3.** Beside *Hidden event alerts*, click *+* icon to display a list of event alerts.

**4.** Select the event alerts you want to hide. The selected events display in the *Hidden event alerts* list. In the *Hidden event alerts* list, click *X* beside an event to remove it from the hidden event list. **5.** Click *Close* to close the list of events available for selection.

<!-- page 79 -->

**6.** Click *OK*. Alerts in the *Hidden event alerts* list are not displayed in the Notification Center.

**To configure alert notification settings in the CLI:**

**1.** Show the event alerts:

```
config gui-notifications
                          event-alerts
# show
config gui-notifications event-alerts
    edit "AlertFanFailure"
    next
    edit "AlertHaSyncFail"
    next
    edit "AlertHighTemperature"
    next
    edit "AlertPsuFailure"
    next
    edit "AlertPsuFailureWarning"
    next
    edit "AlertPsuRedundancyFailure"
    next
    edit "AlertPsuRedundancyDegrade"
    next
    edit "AlertFileConserveMode"
    next
    edit "AlertMemConserveMode"
    next
end
```

**2.** Get information about an alert: For `AlertFanFailure`, `display-alert` is enabled.

```
edit
      AlertFanFailure
# get
name
                    : AlertFanFailure
display-alert
                    : enable
```

**3.** Disable `display-alert`:

```
set display-alert disable
end
```

**4.** Show the alert to verify `display-alert` is disabled:

```
show gui-notifications
                        event-alerts AlertFanFailure
config gui-notifications event-alerts
    edit "AlertFanFailure"
        set display-alert disable
    next
end
```

<!-- page 80 -->
**To enable synchronization override in the CLI:**

On the root FortiGate, enable synchronization of notification settings from root FortiGate to the downstream FortiGates:

```
config gui-notifications settings
    set override-sync enable
end
```
