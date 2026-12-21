---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Agentless VPN"
title: "Agentless VPN portal configurations"
pages: [3790, 3792]
---

# Agentless VPN portal configurations

<!-- page 3790 -->

An Agentless VPN portal enables users to access network resources through a secure channel using a web browser. System administrators can configure login privileges and available network resources for users. The portal configuration determines what displays for users logged in to the portal. Both system administrators and users can customize the Agentless VPN portal.

The following predefined, default Agentless VPN portal configurations are available with specific settings for Agentless VPN:

- full-access: Agentless VPN is enabled.

- tunnel-access: Agentless VPN is disabled.

- web-access: Agentless VPN is enabled.

Custom Agentless VPN portals can also be configured.

**To configure a custom Agentless VPN portal:**

**1.** Go to *VPN > Agentless VPN Portals* and click *Create New*. **2.** Configure the following settings as needed:

| **GUI option** | **Description** |
|---|---|
| *Name* | Enter the portal name. |
| *Limit Users to One Agentless* *VPN Connection at a Time* | This option is disabled by default. When enabled, once a user logs in to the portal, they cannot go to another system and log in with the same credentials again. |
| *Web Mode* | This option enables or disables Agentless VPN. By default, this option is enabled for new Agentless VPN portals and hidden from the GUI. The option is visible in the GUI after being disabled using the CLI. |

| *Landing page* | If using a custom landing page, users will be redirected to the provided URL after login. |
|---|---|
| *URL* | Enter the URL that users will be redirected to after login. This option is only available when *Landing page* is set to *Custom*. |
| **GUI option** | **Description** |

| *Portal Message* | Enter a message that appears at the top of the web portal screen (default = *Agentless VPN Portal*). |
|---|---|
| *Theme* | Select a color theme from the dropdown. |
| *Default protocol* | Select the default protocol to be visible under *Quick Connection*. |
| *Show Session* *Information* | Enable to display session information in the top banner of the Agentless portal (username, amount of time logged in, and traffic statistics). |
| *Show Connection* *Launcher* | Enable to display the *Quick Connection* button. |
| *Show Login* *History* | Enable to display the user's login history (*History*). |
| *User Bookmarks* | Enable to allow users to add their own bookmarks (*New Bookmark*). |
| *Display predefined* *bookmarks* | Enable to display the web portal bookmark widget. |
| *Focus bookmarks* | Enable to prioritize the placement of the bookmark section over the quick-connection section in the Agentless VPN application. |
| *SSO Credentials* | Enable Single sign-on credentials. When using Agentless VPN login, `encrypt-and-store-password` must be enabled in Agentless VPN settings. This option is only available when *Landing page* is set to *Custom*. |
| *Rewrite Content* *IP/UI/* | Enable contents rewrite for URIs containing `IP-address/ui/`. |
| *RDP/VNC* *clipboard* | Enable to support RDP/VPC clipboard functionality. |
| *Predefined* *Bookmarks* | Use the table to create and edit predefined bookmarks. See To create a predefined administrator bookmark in FortiOS: on page 3795 for more details. |

<!-- page 3791 -->

**3.** Click *OK*.

By default, the browser's language preference is automatically detected and used by the Agentless VPN web portal login page. The system language can still be used by changing the settings on the *Agentless VPN Settings* page of the GUI, or disabling browser-language detection in the CLI. See Showing the Agentless VPN web portal login page in the browser's language on page 3805 for more details.

<!-- page 3792 -->
