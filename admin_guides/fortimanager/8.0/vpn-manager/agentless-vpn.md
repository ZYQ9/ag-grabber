---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "VPN Manager"
title: "Agentless VPN"
pages: [836, 847]
---

# Agentless VPN

<!-- page 836 -->

You can use the *VPN Manager > Agentless VPN* panes to create and monitor Agentless VPNs.

Agentless VPN includes the following topics:

- Agentless VPN settings on page 837

- Agentless VPN portals on page 840

- Agentless VPN monitor on page 847

<!-- page 837 -->

## Agentless VPN settings

Go to *VPN Manager > Agentless VPN Settings* to manage Agentless VPN settings.

The following options are available:

| **Install Wizard** | Launch the *Install Wizard* to install Agentless VPN settings to devices. |
|---|---|
| **Create New** | Create a new Agentless VPN with the *Create New Agentless VPN Settings* pane. See Creating Agentless VPNs on page 837. |
| **Edit** | Edit the selected VPN. This option is also available from the right-click menu. See Editing Agentless VPNs on page 839. |
| **Delete** | Delete the selected VPN or VPNs. This option is also available from the right-click menu. See Deleting Agentless VPNs on page 840. |
| **Column Settings** | Configure which columns are displayed, or click *Reset to Default* to reset the display to the default columns. |
| **Search** | Enter a search term to search the VPN list. |

### Creating Agentless VPNs

To create Agentless VPNs, you must be logged in as an administrator with sufficient privileges. Multiple VPNs can be created.

<!-- page 838 -->

**To add an Agentless VPN:**

**1.** Go to *VPN Manager > Agentless VPN Settings*. **2.** Click *Create New* in the content toolbar. The *Create New Agentless VPN Settings* pane is displayed.

**3.** Configure the following settings, then click *OK* to create the VPN.

| **Device** | Select a FortiGate device or VDOM. |
|---|---|

<!-- page 839 -->

| **Connecting Settings** | Specify the connection settings. Define how users can connect and interact with Agentless VPN portals on this FortiGate. |
|---|---|

| **Listen on** **Interface(s)** | Define the interface the FortiGate will use to listen for Agentless VPN requests. This is generally your external interface. |
|---|---|
| **Listen on Port** | Enter the port number for HTTPS access. |
| **Redirect HTTP to** **Agentless VPN** | Enable to redirect HTTP to Agentless VPN. |
| **Restrict Access** | Allow access from any hosts, or limit access to specific hosts. If limiting access, select the hosts that have access in the *Hosts* field. |
| **Idle Logout** | Select to enable idle timeout. When enabled, enter the amount of time that the connection can remain inactive before timing out in the*Inactive For* field, in seconds(10 - 28800, default = 300). This setting applies to the Agentless VPN session. The interface does not time out when web application sessions are up. |
| **Server** **Certificate** | Select the signed server certificate to use for authentication. Alternately, select a certificate template that is configured to use the FortiManager CA. See Certificate templates on page 358. |
| **Require Client** **Certificate** | Select to use group certificates for authenticating remote clients. When the remote client initiates a connection, the FortiGate unit prompts the client for its client-side certificate as part of the authentication process. . |
| **Language** | Choose *System* or *Browser* preference to determine the language to use for the Agentless VPN web portal. • *System* uses the system or portal's configured language. • *Browser Preference* will attempt to find a matching language based on the client's browser. |

| **Authentication/Portal Mapping** | By default, all users see the same SSL VPN portal. The Authentication/Portal Mapping table allows you to assign different portals to different users and groups. The default portal cannot be empty. |
|---|---|

| **Create New** | Create a new authentication/portal mapping entry. Select the *Users*, *Groups*, *Realm*, and *Portal*, then click *OK*. |
|---|---|
| **Edit** | Edit the selected mapping. |
| **Delete** | Delete the selected mapping or mappings. |

| **Advanced Options** | Configure advanced Agentless VPN options. For information, see the *FortiOS CLI Reference*. |
|---|---|

### Editing Agentless VPNs

To edit an Agentless VPN, you must be logged in as an administrator with sufficient privileges. The device cannot be edited.

<!-- page 840 -->

**To edit an Agentless VPN:**

**1.** Go to *VPN Manager > Agentless VPN Settings*. **2.** Double-click on a VPN, right-click on a VPN and then select *Edit* from the menu, or select the VPN then click *Edit* in the toolbar. The *Edit Agentless VPN Settings* pane opens. **3.** Edit the settings as required, and then select *OK* to apply the changes.

### Deleting Agentless VPNs

To delete an Agentless VPN or VPNs, you must be logged in as an administrator with sufficient privileges.

**To delete Agentless VPNs:**

**1.** Go to *VPN Manager > Agentless VPN Settings*. **2.** Select the VPN or VPNs you need to delete. **3.** Click *Delete* in the toolbar, or right-click and select *Delete*. **4.** Select *OK* in the confirmation box to delete the selected VPN or VPNs.

## Agentless VPN portals

The Agentless VPN portal enables remote users to access internal network resources through a secure channel using a web browser. FortiGate administrators can configure login privileges for system users as well as the network resources that are available to the users.

There are three pre-defined default portal profiles:

- *full-access*: Agentless VPN is enabled.

- *tunnel-access*: Agentless VPN is disabled.

- *web-access*: Agentless VPN is enabled.

Each portal type includes similar configuration options. You can also create custom portal profiles.

To manage portal profiles, go to *VPN Manager > Agentless VPN Portals*.

The following options are available:

| **Create New** | Create a new portal profile. |
|---|---|
| **Edit** | Edit the selected profile. |
| **Delete** | Delete the selected profile or profiles. |
| **Column Settings** | Adjust the visible columns. |
| **Search** | Enter a search term to search the portal profile list. |

<!-- page 841 -->

### Creating Agentless VPN portal profiles

To create Agentless VPN portal profiles, you must be logged in as an administrator with sufficient privileges. Multiple profiles can be created.

<!-- page 842 -->

**To create portal profiles:**

**1.** Go to *VPN Manager > Agentless VPN Portals*. **2.** Click *Create New* in the toolbar. The *Create New Portal Profile* pane is displayed.

<!-- page 843 -->

**3.** Configure the following settings, then select *OK* to create the profile.

| **Name** | Enter a name for the portal. |
|---|---|
| **Limit Users to One** **Agentless VPN Connection** **at a Time** | This option is disabled by default. When enabled, once a user logs in to the portal, they cannot go to another system and log in with the same credentials again. |
| **Allow User Access** | Choose the protocols to enable for user access. |
| **Web Mode** | Select to enable web mode access. |

| **Landing page** | Select Default or Custom. When Custom is selected, you can specify the landing page *URL* and *SSO Credential*. |
|---|---|
| **Portal Message** | The text header that appears on the top of the web portal. |
| **Theme** | A color styling specifically for the web portal: *blue*, *green*, *mariner*, *melongene*, or *red*. |
| **Default Protocol** | Select a default protocol. |
| **Show Session** **Information** | Display the *Session Information* widget on the portal page. The widget displays the log in name of the user, the amount of time the user has been logged in, and the inbound and outbound traffic statistics. |
| **Show Connection** **Launcher** | Display the *Connection Launcher* widget on the portal page. Use the widget to connect to an internal network resource without adding a bookmark to the bookmark list. You select the type of resource and specify the URL or IP address of the host computer. |
| **Show Login** **History** | Include user log in history on the web portal, then specify the number of history entries. |
| **User Bookmarks** | Include bookmarks on the web portal. Bookmarks are used as links to internal network resources. When a bookmark is selected from a bookmark list, a pop-up window opens with the web page. VNC and RDP require a browser plugin. FTP and Samba replace the bookmarks page with an HTML file-browser. |
| **Display** **predefined** **bookmarks** | Enable or disable the option to display predefined bookmarks. |
| **Focus bookmarks** | Enable to prioritize the placement of the bookmark section over the quick-connection section in the Agentless VPN application. |
| **Rewrite Content** **IP/UI/** | Enable or disable contents rewrite for URIs containing IP-address/ui/. |
| **RDP/VNC** **clipboard** | Enable or disable support of RDP/VPC clipboard functionality. |
| **Predefined** **Bookmarks** | Configure the list of predefined bookmarks. Click *Create New* to add a bookmark. See Predefined bookmarks on page 844 for information. |
| **Enable FortiClient Download** | Select to enable FortiClient downloads. |

| **Download Method** | Select the method to use for downloading FortiClient from the Agentless VPN portal. Choose between *Direct* and *Agentless-* *VPN Proxy*. This option is only available when *Enable FortiClient Download* is *On*. |
|---|---|
| **Customize** **Download** **Location** | Select to specify a custom location to use for downloading FortiClient. You can specify a location for FortiClient (Windows) and FortiClient (Mac). Type the URL in the *Windows* box and/or *Mac* box. This option is only available when *Enable FortiClient Download* is *On*. |

| **Advanced Options** | Configure advanced options. For information, see the *FortiOS CLI* *Reference*. |
|---|---|

<!-- page 844 -->

### Predefined bookmarks

Bookmarks are used as links to specific resources on the network. When a bookmark is selected from a bookmark list, a window opens with the requested web page. RDP and VNC open a window that requires a browser plug-in. FTP replaces the bookmark page with an HTML file-browser.

A web bookmark can include log in credentials to automatically log the Agentless VPN user into the web site. When the administrator configures bookmarks, the web site credentials must be the same as the user’s Agentless VPN credentials. Users configuring their own bookmarks can specify alternative credentials for the web site.

Predefined bookmarks can be added to portal profiles when creating or editing a profile.

**To create a predefined bookmark:**

**1.** Go to *VPN Manager > Agentless VPN Portals*. **2.** Edit an existing profile, or create a new profile. See Editing portal profiles on page 846 or Creating Agentless VPN portal profiles on page 841. **3.** Click *Create New* in the *Predefined Bookmarks* field. *Enable Web Mode* must be selected for this field to be available. The *Create New Bookmark* dialog box opens. The available options will vary depending on the selected type.

<!-- page 845 -->

**4.** Configure the following settings, then select *OK* to create the bookmark.

| **Name** | Enter a name for the bookmark. |
|---|---|
| **Type** | • Select the bookmark type: • *FTP* • *HTTP/HTTPS* • *RDP* • *SFTP* • *SMB* • *SSH* • *TELNET* • *VNC* |
| **URL** | Enter the bookmark URL. Available when the *Type* is: *HTTP/HTTPS*. |
| **Folder** | Enter the bookmark folder. Available when the *Type* is: *FTP*, *SFTP*, or *SMB*. |
| **Host** | Enter the host name. Available when the *Type* is: *RDP*, *SSH*, *TELNET*, or *VNC*. |
| **Port** | Enter the port number. Available when the *Type* is: *RDP* or *VNC*. |
| **Username** | Enter the user name. Available when the *Type* is: *RDP*. |
| **Password** | Enter the password. Available when the *Type* is: *RDP* or *VNC*. |
| **Keyboard Layout** | Select the keyboard layout from one available in the dropdown menu. |
|  | Available when the *Type* is: *RDP*. |
| **Security** | Select the security type: • *Allow the server to choose the type of security* • *Network Level Authentication* • *Standard RDP encryption* • *TLS encryption*. Available when the *Type* is: *RDP*. |
| **Description** | Optionally, enter a description of the bookmark. |
| **Single Sign-on** | Select the SSO setting for links that require authentication: *Disabled*, *SSL* *VPN Login*, or *Alternative*. If *Alternative* is selected, provide the *SSO Username* and *SSO Password*. Available when the *Type* is: *FTP*, *HTTP/HTTPS*, *RDP*, *SFTP*, or *SMB*. |
| **Color depth** | Configure the color depth as 8-bit, 16-bit, or 32-bit. Available when the *Type* is: *RDP*. |
| **Screen Width/Screen** **Height** | Configure the screen width and height. Available when the *Type* is: *RDP*. |

<!-- page 846 -->

**To edit a bookmark:**

**1.** Go to *VPN Manager > Agentless VPN Portals*. **2.** Edit and existing profile, or create a new profile. See Editing portal profiles on page 846 or Creating Agentless VPN portal profiles on page 841. **3.** Click the *Edit* icon in the bookmark row. The *Bookmark* dialog box opens. **4.** Edit the bookmark as required, then click *OK* to apply your changes.

**To delete a bookmark:**

**1.** Go to *VPN Manager > Agentless VPN Portals*. **2.** Edit and existing profile, or create a new profile. See Editing portal profiles on page 846 or Creating Agentless VPN portal profiles on page 841. **3.** Click the *Delete* icon in the bookmark row.

### Editing portal profiles

To edit a portal profile, you must be logged in as an administrator with sufficient privileges. The device cannot be edited.

**To edit a portal profile:**

**1.** Go to *VPN Manager > Agentless VPN Portals*. **2.** Double-click on a profile, right-click on a profile and then select *Edit* from the menu, or select the profile then click *Edit* in the toolbar. The *Edit Portal Profile* pane opens. **3.** Edit the settings as required, and then select *OK* to apply the changes.

<!-- page 847 -->

### Deleting portal profiles

To delete a portal profile or profiles, you must be logged in as an administrator with sufficient privileges.

**To delete portal profiles:**

**1.** Go to *VPN Manager > Agentless VPN Portals*. **2.** Select the profile or profiles you need to delete. **3.** Click *Delete* in the toolbar, or right-click and select *Delete*. **4.** Select *OK* in the confirmation box to delete the selected profile or profiles.

## Agentless VPN monitor

Agentless VPNs can be monitored by going to *VPN Manager > Agentless VPN Monitor*.

The following information is shown:

| **Device** | The device or VDOM name. |
|---|---|
| **User** | The user name. |
| **Remote Host** | The remote host. |
| **Last Login** | The time of the last log in. |
| **Active Connections** | The number of active connections on the VPN. |
