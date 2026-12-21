---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Agentless VPN"
title: "Agentless VPN bookmarks"
pages: [3793, 3796]
---

# Agentless VPN bookmarks

<!-- page 3793 -->

The *Bookmarks* widget displays bookmarks configured by administrators and users. Administrator bookmarks cannot be edited, and they are configured in FortiOS. Users can add, edit, and delete their own bookmarks within the web portal.

The FortiGate forwards client requests to servers on the internet or internal network. To use the web portal applications, add the URL, IP address, or name of the server application to the *Bookmarks* list. Once a bookmark is created, click the bookmark icon to initiate a session.

To access a destination without adding a bookmark to the *Your Bookmarks* list, use the Quick Connection tool. See Quick Connection tool on page 3792 for more details.

<!-- page 3794 -->

## Configuring bookmarks

The following table summarizes which options can be configured based on the bookmark type in the Agentless VPN web portal:

| **Setting** | **HTTP/** **HTTPS** | **FTP** | **SMB** | **SFTP** | **RDP** | **VNC** | **SSH** | **Telnet** |
|---|---|---|---|---|---|---|---|---|
| *URL* | ✔ |  |  |  |  |  |  |  |
| *Folder* |  | ✔ | ✔ | ✔ |  |  |  |  |
| *Host* |  |  |  |  | ✔ | ✔ | ✔ | ✔ |
| *Domain* |  |  | ✔ |  |  |  |  |  |
| *Port* |  |  |  |  | ✔ | ✔ |  |  |
| *Description* | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| *Password* |  |  |  |  |  | ✔ |  |  |
| *SSO Credentials* | ✔ | ✔ | ✔ | ✔ |  |  |  |  |
| *Agentless VPN Login* | ✔ | ✔ | ✔ | ✔ |  |  |  |  |
| *SSO Form Data* | ✔ |  |  |  |  |  |  |  |

| *Form Key* | ✔ |
|---|---|
| *Form Value* | ✔ |

| *Alternative* | ✔ | ✔ | ✔ | ✔ |
|---|---|---|---|---|

| *Username* | ✔ | ✔ | ✔ | ✔ |
|---|---|---|---|---|
| *Password* | ✔ | ✔ | ✔ | ✔ |

| *Use Agentless VPN* *Credentials* | ✔ |
|---|---|

| *Username* | ✔ |
|---|---|
| *Password* | ✔ |

| *Color Depth Per Pixel** | ✔ |
|---|---|
| *Screen Width** | ✔ |
| *Screen Height** | ✔ |
| *Keyboard Layout* | ✔ |
| *Security* | ✔ |
| *Preconnection ID* | ✔ |
| *Preconnection Blob* | ✔ |

<!-- page 3795 -->

| **Setting** | **HTTP/** **HTTPS** | **FTP** | **SMB** | **SFTP** | **RDP** | **VNC** | **SSH** | **Telnet** |
|---|---|---|---|---|---|---|---|---|
| *Load Balancing Information* |  |  |  |  | ✔ |  |  |  |
| *Restricted Admin Mode* |  |  |  |  | ✔ |  |  |  |

*** = This setting can only be configured by an administrator.

**To create a user bookmark in the web portal:**

**1.** Log in to the Agentless VPN web portal. **2.** Under *Bookmarks*, click *Create new bookmark for <username>*. **3.** Enter a *Name*. **4.** Select a *Protocol* type, and configure the type-based settings using the table above. **5.** Click *OK*.

**To create a predefined administrator bookmark in FortiOS:**

**1.** Go to *VPN > Agentless VPN Portals*, and double-click a portal to edit it. **2.** In the *Predefined Bookmarks* table, click *Create New*. The *New Bookmark* pane appears. **3.** Enter a *Name*. **4.** Select a protocol *Type*, and configure the settings based on its type. **5.** Click *OK* to save the bookmark settings. **6.** Click *OK* to save the portal settings.

## Configuring group-based Agentless VPN bookmarks

Administrators can add bookmarks for users in the same user group. Agentless VPN will only output the matched group name entry to the client. This setting can only be configured in the CLI.

**To add bookmarks for users in the same user group:**

**1.** Enable group bookmarks in the web portal settings:

```
config vpn ssl web portal
    edit <name>
        set user-group-bookmark enable
    next
end
```

**2.** Configure the user group bookmark:

```
config vpn ssl web user-group-bookmark
    edit <name>
        config bookmarks
            edit <name>
                ...
            next
        end
    next
end
```

<!-- page 3796 -->
