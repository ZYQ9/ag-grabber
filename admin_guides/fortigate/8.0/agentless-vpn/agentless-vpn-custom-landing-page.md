---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Agentless VPN"
title: "Agentless VPN custom landing page"
pages: [3806, 3811]
---

# Agentless VPN custom landing page

<!-- page 3806 -->

An Agentless VPN user can log in to the Agentless VPN portal and be redirected to a custom landing page. The custom landing page can be configured in *VPN > Agentless VPN Portals* by setting the portal *Landing page* to *Custom* or by using the command `config landing-page`.

The landing page can accept SSO credentials as well as SSO from form data. This allows administrators to streamline web application access for their users. The custom redirected portal has a logout button so that when users log out from the web application, they are also logged out from the Agentless VPN connection.

## Example

In the following example, the Agentless VPN portal settings are configured so that the URL of the custom landing page of FGT_A is set to the FGT_B login page. Therefore, when a web user is logging into FGT_A's Agentless VPN portal, they will automatically be redirected to FGT_B, where the SSO username and password

<!-- page 3807 -->

are passed into the username and password input fields. This allows for single sign on of the connecting user into FGT_B through the Agentless VPN.

**To configure a custom landing page from the CLI:**

**1.** Configure the user and user group:

```
config user local
    edit "custom_landing_user"
        set type password
        set passwd ********
    next
end
config user group
    edit "ssl-web-group"
        set member "custom_landing_user"
    next
end
```

**2.** Configure the Agentless VPN portal:

```
config vpn ssl web portal
    edit "custom_landing"
        set web-mode enable
        set landing-page-mode enable
        config landing-page
            set url "https://172.16.200.2/login"
            set sso static
            config form-data
                edit "username"
                    set value "admin"
                next
                edit "secretkey"
                    set value "1"
                next
            end
            set sso-credential alternative
            set sso-username "admin"
            set sso-password ********
        end
    next
end
```

**3.** Configure the Agentless VPN settings:

```
config vpn ssl settings
    set banned-cipher SHA1 SHA256 SHA384
    set servercert "fgt_gui_automation"
    set port 1443
    set source-interface "port1"
    set source-address "all"
    set source-address6 "all"
    set default-portal "portal-access-disabled"
    config authentication-rule
        edit 1
            set groups "ssl-web-group"
            set portal "custom_landing"
        next
    end
    set encrypt-and-store-password enable
end
```

<!-- page 3808 -->
**4.** Configure the firewall policy:

```
config firewall policy
    edit 1
        set name "testpolicy"
        set srcintf "ssl.root"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set srcaddr6 "all"
        set dstaddr6 "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
        set groups "ssl-web-group"
    next
end
```

**To configure a custom landing page from the GUI:**

**1.** Configure the user and user group: **a.** Go to *User & Authentication > User Definition* to create the `custom_landing_user` user. **b.** Go to *User & Authentication > User Groups* to create the `ssl-web-group` user group with the member `custom_landing_user`. **2.** Configure the Agentless VPN portal: **a.** Go to *VPN > Agentless VPN Portals*. **b.** Click *Create New*. **c.** Enter `custom_landing` as the *Name*. **d.** Set *Landing Page* to *Custom*. **e.** Enter the FGT_B login page *URL*. **f.** Enable *SSO Credentials* and select *Alternative*. **g.** Enable *SSO form data* and enter the form keys and values.

<!-- page 3809 -->

**h.** Click *OK*. **3.** Configure the Agentless VPN settings: **a.** Go to *VPN > Agentless VPN Settings*. **b.** Set *Listen on Interface(s)* to *port1*. **c.** Set *Listen on Port* to *1443*. **d.** Set *Server Certificate* to *fgt_gui_automation*. **e.** Create a new *Authentication/Portal Mapping* for group *ssl-web-group* mapping the portal *custom-* *landing*. **f.** Click *Apply*. **4.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Configure the following settings:

| **Name** | testpolicy |
|---|---|
| **Incoming Interface** | ssl.root |
| **Outgoing Interface** | wan1 |
| **Source** | all |
| **User/group** | ssl-web-group |
| **Destination** | all |
| **Schedule** | always |
| **Service** | ALL |
| **Action** | ACCEPT |

<!-- page 3810 -->

**c.** Enable *NAT*. **d.** Enable *Log Allowed Traffic* and set it to *All Sessions*. **e.** Click *OK*.

Once the Agentless VPN portal is configured, the connected user can access FGT_B through the FGT_A Agentless VPN portal.

**To access FGT_B through the FGT_A Agentless VPN portal:**

**1.** Enter your SSO credentials in the Agentless VPN login fields.

The landing page is redirected to the FGT_B GUI automatically.

<!-- page 3811 -->
