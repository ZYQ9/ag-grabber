---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Fortinet Security Fabric"
title: "Configuring the Security Fabric with SAML"
pages: [5045, 5059]
---

# Configuring the Security Fabric with SAML

<!-- page 5045 -->

Security Assertion Markup Language (SAML) is an open standard for exchanging authentication and authorization data between one Identity Provider (IdP) and one or more Service Providers (SP). Both parties exchange messages using the XML protocol as transport. FortiGate firewall devices can be configured as IdPs or SPs.

When the Security Fabric is enabled, you can configure the root FortiGate as the IdP. You can also configure downstream FortiGates to be automatically configured as SPs, with all links required for SAML communication, when added to the Security Fabric. Administrators must still be authorized on each device. Credentials are verified by the root FortiGate, and login credentials are shared between devices. Once authorized, an administrator can move between Fabric devices without logging in again.

Optionally, the downstream FortiGate can also be manually configured as an SP, and then linked to the root FortiGate.

The authentication service is provided by the root FortiGate using local system admin accounts for authentication. Any of the administrator account types can be used for SAML log in. After successful authentication, the administrator logs in to the first downstream FortiGate SP, and can then connect to other downstream FortiGates that have the SSO account properly configured, without needing to provide credentials again, as long as admins use the same browser session. In summary, the root FortiGate IdP performs SAML SSO authentication, and individual device administrators define authorization on FortiGate SPs by using security profiles.

## Configuring single-sign-on in the Security Fabric

SAML SSO enables a single FortiGate device to act as the identify provider (IdP), while other FortiGate devices act as service providers (SP) and redirect logins to the IdP.

<!-- page 5046 -->

Only the root FortiGate can be the identity provider (IdP). The downstream FortiGates can be configured as service providers (SP).

The process is as follows:

**1.** Configuring the root FortiGate as the IdP on page 5046 **2.** Configuring a downstream FortiGate as an SP on page 5047 **3.** Configuring certificates for SAML SSO on page 5049 **4.** Verifying the single-sign-on configuration on page 5050

You can also use the CLI. See CLI commands for SAML SSO on page 5051.

### Configuring the root FortiGate as the IdP

**To configure the root FortiGate as the IdP:**

**1.** Log in to the root FortiGate. **2.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **3.** Enable *SAML Single Sign-On*. The *Mode* field is automatically populated as *Identity Provider (IdP)*. **4.** Enter an IP address in the *Management IP/FQDN* field. **5.** Enter a management port in the *Management port* field. The *Management IP/FQDN* will be used by the SPs to redirect the login request. The *Management IP/FQDN* and *Management port* must be reachable from the user's device.

<!-- page 5047 -->

**6.** Select the *IdP certificate*.

**7.** Click *OK*.

### Configuring a downstream FortiGate as an SP

There are two ways to configure the downstream FortiGate:

- From the root FortiGate

- From within the downstream device

An SP must be a member of the Security Fabric before you configure it.

**To configure the downstream FortiGate from the root FortiGate:**

**1.** Log in to the root FortiGate. **2.** Go to *Dashboard > Status* and locate the *Security Fabric* widget.

<!-- page 5048 -->

**3.** In the topology tree, hover over a FortiGate and click *Configure*.

The *Configure* pane opens. **4.** Select a *SAML Single Sign-On* option. *Auto* sets the device to SP mode. *Manual* allows you to configure the SSO settings by clicking *Advanced Options*. **5.** Select a *Default login page* option. **6.** Select one of the following *Default admin profile* types: *prof_admin*, *super_admin*, or *super_admin_readonly*. **7.** Enter an IP address in the *Management IP/FQDN* field. **8.** Enter a management port in the *Management port* field. The *Management IP/FQDN* will be used by the IdP and so other SPs can redirect to each other. The *Management port* must be reachable from the user's device. **9.** Click *OK*.

**To configure the downstream FortiGate within the device:**

**1.** Log in to the downstream FortiGate. **2.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **3.** In the *Settings* tab, select a *SAML Single Sign-On* option. *Auto* sets the device to SP mode. *Manual* allows you to configure the SSO settings by clicking *Advanced Options*. **4.** Select a *Default login page* option.

<!-- page 5049 -->

**5.** Select one of the following *Default admin profile* types: *prof_admin*, *admin_no_access*, *super_admin*, or *super_admin_readonly*. **6.** Enter an IP address in the *Management IP/FQDN* field. **7.** Enter a management port in the *Management port* field. The *Management IP/FQDN* will be used by the IdP and so other SPs can redirect to each other. The *Management port* must be reachable from the user's device. **8.** Click *OK*.

### Configuring certificates for SAML SSO

Because communication between the root FortiGate IdP and FortiGate SPs is secured, you must select a local server certificate in the *IdP certificate* option on the root FortiGate. When downstream SPs join the IdP (root FortiGate), the SP automatically obtains the certificate.

In the following SP example, the *IdP certificate* displays *REMOTE_Cert_2*, which is the root server certificate for the IdP:

It is possible to manually import a certificate from an SP to the IdP so it can be used for authentication.

**To manually import an SP certificate to an IdP:**

**1.** Add the certificate: **a.** On the SP, go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **b.** Click *Advanced Options*. The *SAML SSO* pane opens. **c.** Enable *SP certificate* and select a certificate from the dropdown box. **d.** Click *Download*. The certificate is downloaded on the local file system. **e.** Click *OK* to close the *SAML SSO* pane. **f.** Click *OK* to close the *Security Fabric Setup* card.

<!-- page 5050 -->

**2.** Import the certificate: **a.** On the IdP, go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **b.** Click *Advanced Options*. The *SAML SSO* pane opens. **c.** In the *Service Providers* table, select the SP from step 1 and click *Edit*. **d.** Enable *SP certificate* and in the dropdown box, click *Import*.

The *Upload Remote Certificate* window opens. **e.** Click *Upload* and select the certificate downloaded in step 1. **f.** Select *REMOTE_Cert_2*. **g.** Click *OK*. The certificate is imported. **h.** In the *IdP certificate* list, select the certificate that you imported. **i.** Click *OK* to close the *SAML SSO* pane. **j.** Click *OK* to close the *Security Fabric Setup* card.

### Verifying the single-sign-on configuration

After you have logged in to a Security Fabric member using SSO, you can navigate between any Security Fabric member with SSO configured.

**To navigate between Security Fabric members:**

**1.** Log in to a Security Fabric member that is using SSO. **2.** In the top banner, click the name of the device you are logged in to. A list of Security Fabric members displays.

<!-- page 5051 -->

**3.** Click a Security Fabric member. The login page appears. Click *Sign in with Security Fabric*.

**4.** A prompt appears that an SSO administrator account has been created. Click *Continue*.

You are now logged in to the Security Fabric member with SSO. The letters "SSO" also display beside the user name in the top banner. **5.** Go to *System > Administrators > Single-Sign-On Administrator* to view the list of SSO admins created.

## CLI commands for SAML SSO

To enter a question mark (`?`) or a tab, Ctrl + V must be entered first. Question marks and tabs cannot be typed or copied into the CLI Console or some SSH clients.

**To configure the IdP:**

```
config system saml
    set status enable
    set role identity-provider
    set cert "Fortinet_Factory"
    set server-address "172.16.106.74"
    config service-providers
        edit "csf_172.16.106.74:12443"
            set prefix "csf_ngczjwqxujfsbhgr9ivhehwu37fml20"
            set sp-entity-id "http://172.16.106.74/metadata/"
            set sp-single-sign-on-url "https://172.16.106.74/saml/?acs"
            set sp-single-logout-url "https://172.16.106.74/saml/?sls"
            set sp-portal-url "https://172.16.106.74/saml/login/"
            config assertion-attributes
                edit "username"
                next
                edit "tdoc@fortinet.com"
                    set type email
                next
            end
        next
    end
end
```

<!-- page 5052 -->
**To configure an SP:**

```
config system saml
    set status enable
    set cert "Fortinet_Factory"
    set idp-entity-id "http://172.16.106.74/saml-idp/csf_
ngczjwqxujfsbhgr9ivhehwu37fml20/metadata/"
    set idp-single-sign-on-url "https://172.16.106.74/csf_
ngczjwqxujfsbhgr9ivhehwu37fml20/login/"
    set idp-single-logout-url "https://172.16.106.74/saml-idp/csf_
ngczjwqxujfsbhgr9ivhehwu37fml20/logout/"
    set idp-cert "REMOTE_Cert_1"
    set server-address "172.16.106.74:12443"
end
```

**To configure an SSO administrator:**

```
config system sso-admin
    edit "SSO-admin-name"
        set accprofile <SSO admin user access profile>
        set vdom <Virtual domain(s) that the administrator can access>
    next
end
```

## SAML SSO with pre-authorized FortiGates

You can set up SAML SSO authentication in a Security Fabric environment by starting with a root FortiGate that has one or more pre-authorized FortiGates.

After the initial configuration, you can add more downstream FortiGates to the Security Fabric, and they are automatically configured with default values for a service provider.

**To set up basic SAML SSO for the Security Fabric:**

**1.** Log in to the root FortiGate of the Security Fabric. **2.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **3.** Join two pre-authorized FortiGates to the root FortiGate (see Configuring the root FortiGate and downstream FortiGates on page 4848).

<!-- page 5053 -->

**4.** Configure the IdP (see Configuring the root FortiGate as the IdP on page 5046). **5.** Configure the SPs (see Configuring a downstream FortiGate as an SP on page 5047).

## Navigating between Security Fabric members with SSO

After you have logged in to a Security Fabric member by using SSO, you can navigate between any Security Fabric member with SSO configured. This can be done using the Security Fabric members dropdown menu or by logging in to a FortiGate SP from the root FortiGate IdP.

**Security Fabric members dropdown**

The Security Fabric members dropdown menu allows you to easily switch between all FortiGate devices that are connected to the Security Fabric. You can also use this menu to customize a FortiGate in the Security Fabric.

**To navigate between Security Fabric members:**

**1.** Log in to a Security Fabric member by using SSO. **2.** In the top banner, click the name of the device you are logged into with SSO. A list of Security Fabric members is displayed.

**3.** Click the Security Fabric member. You are logged in to the Security Fabric member without further authentication.

**To customize a FortiGate in the Security Fabric:**

**1.** In the Security Fabric members dropdown menu, hover the cursor over a FortiGate so the tooltip is shown. **2.** Click *Configure*. The *Configure* pane opens. **3.** Edit the settings as required. **4.** Click *OK*.

**Logging in to an SP from the root IdP**

The following example describes how to log in to a root FortiGate IdP, and navigate to other FortiGate SPs in the Security Fabric without further authentication. The local administrator account is named *test3*. The local administrator account must also be available as an SSO administrator account on all downstream FortiGate SPs. Different tabs of the same browser are used to log in to the various FortiGates.

**To log in to a FortiGate SP from a root FortiGate IdP:**

**1.** Log in to the root FortiGate IdP by using the local administrator account. In this example, the local administrator account is named *test3*.

<!-- page 5054 -->

**2.** Go to *Dashboard > Status* and locate the *Security Fabric* widget. **3.** In the topology tree, click one of the downstream FortiGate SPs, and select *Login to <name of FortiGate>*. The login screen is displayed. **4.** In the login screen, select *Single Sign-On*. By using cookies in your local browser for the already-authenticated SSO administrator, FortiGate logs you in to the downstream FortiGate SP as the SSO administrator. In this example, the SSO administrator name is *test3*.

**5.** While still logged into the root FortiGate IdP in your browser, go to the browser tab for the root FortiGate IdP, and log in to another FortiGate SP that is displayed on the *Security Fabric* widget in the GUI.

<!-- page 5055 -->

SAML SSO login uses *SAML_IDP* session cookies of already authenticated admin users in your local browser cache to send to the root FortiGate IdP for authentication. If your browser cache is manually cleared, or you close your browser, you must authenticate again.

It is possible to log in to one downstream FortiGate SP in a Security Fabric, and then open another tab in your browser to connect to another FortiGate SP that is not a member of the Security Fabric. This is useful in cases where the SSO administrator and the local system administrator on the FortiGate SP both have the same login name, but are two different entities.

## Integrating FortiAnalyzer management using SAML SSO

When a FortiGate acting as a Security Fabric root is configured as a SAML SSO identity provider (IdP), the FortiAnalyzer of the Security Fabric can register itself as a service provider (SP). This simplifies the configuration by enabling the setting in FortiAnalyzer to facilitate Fabric SSO access to the FortiAnalyzer once authenticated to the root FortiGate. When signed in using SSO, the FortiAnalyzer includes a Security Fabric navigation dropdown, which allows easy navigation to FortiGates in the Fabric.

**To enable FortiAnalyzer as a Fabric SP in the GUI:**

**1.** On the root FortiGate, go to *Security Fabric > Physical Topology* or *Logical Topology*. **2.** In the topology, click the *FortiAnalyzer* icon and select *Login to FortiAnalyzer*.

<!-- page 5056 -->

**3.** Enter the credentials to log in. A Security Fabric must be configured with the Fabric devices listed under the Fabric name. **4.** See Enabling SAML authentication in a Security Fabric in the FortiAnalyzer Administration Guide for more details.

**To enable FortiAnalyzer as a Fabric SP in the CLI:**

**1.** In FortiAnalyzer, enable the device as a Fabric SP:

```
config system saml
    set status enable
    set role FAB-SP
    set server-address "192.168.1.99"
    set user-auto-create enable
end
```

FortiAnalyzer will register itself on the FortiGate as an appliance. **2.** Verify the configuration in FortiOS:

```
show system saml
config system saml
    set status enable
    set role identity-provider
    set cert "fortigate.domain.tld"
    set server-address "192.168.1.99"
    config service-providers
        edit "appliance_192.168.1.103"
            set prefix "csf_76sh0bm4e7hf1ty54w42yrrv88tk8uj"
            set sp-entity-id "http://192.168.1.103/metadata/"
            set sp-single-sign-on-url "https://192.168.1.103/saml/?acs"
            set sp-single-logout-url "https://192.168.1.103/saml/?sls"
            set sp-portal-url "https://192.168.1.103/saml/login/"
            config assertion-attributes
                edit "username"
                next
                edit "profilename"
                    set type profile-name
                next
            end
        next
    end
end
```

<!-- page 5057 -->
**To navigate between devices using SAML SSO in FortiOS:**

**1.** Log in to the root FortiGate. **2.** Go to *Security Fabric > Physical Topology* or *Logical Topology*. **3.** In the topology, click the *FortiAnalyzer* icon and select *Login to FortiAnalyzer*.

## Integrating FortiManager management using SAML SSO

When a FortiGate is configured as the SAML SSO IdP, FortiManager can be added as an SP.

**To configure FortiManager as a Fabric SP:**

**1.** On the root FortiGate, go to *Security Fabric > Fabric Connectors*, and edit the *Security Fabric Setup* connector. **2.** In the *SAML Single Sign-On* section, click *Advanced Options*. **3.** In the *Service Providers* section, click *Create New*. **4.** Enter a name and a prefix for the SP. FortiOS generates a unique prefix, but you can enter your own. **5.** In *SP address*, enter the FortiManager address including the port number.

**6.** Click *OK*. **7.** In FortiManager, go to *System Settings > SAML SSO* and in the *Single Sign-On Mode* section, click *Service* *Provider (SP)*. **8.** Configure the *IdP Settings*: **a.** For *IdP Type*, click *Fortinet*. **b.** For *IdP Address*, enter the root FortiGate address including the port number. **c.** Enter the *Prefix* of the SP. **d.** For *IdP Certificate*, import the same certificate used on the root FortiGate.

<!-- page 5058 -->

**e.** Click *Apply*.

**9.** To verify that the configuration works, log out of FortiManager and log in using the *Login via Single-Sign-On* link.

## Advanced option - FortiGate SP changes

From a root FortiGate IdP, you can edit each of the FortiGate SPs. For example, you can edit a FortiGate SP to generate a new prefix, or you can add or modify SAML attributes. When you generate a new prefix value, it is propagated to the respective downstream FortiGates.

**To edit an SP from the root FortiGate (IdP):**

**1.** Go to *Security Fabric > Fabric Connectors* and double-click the *Security Fabric Setup* card. **2.** Click *Advanced Options*. The *SAML SSO* pane opens. **3.** In the *Service Providers* table, select a device and click *Edit*. The *Edit Service Provider* pane opens.

<!-- page 5059 -->

**4.** Edit the settings as needed. **5.** Click *OK*.
