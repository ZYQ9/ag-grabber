---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "User & Authentication"
title: "SAML"
pages: [3432, 3478]
---

# SAML

<!-- page 3432 -->

SAML authentication allows a user to complete authentication and authorization between a Service Provider (SP) and an Identity Provider (IdP). It enables Single Sign-On (SSO) by allowing users who have been authenticated against an IdP to be allowed access to different applications (the SPs providing a service such as a web application).

A FortiGate (SP) can provide a web service, such as an Agentless VPN connection, that requires users to be authenticated through SAML. The user identities for the company can be stored remotely in an IdP, such as Microsoft Entra ID. Other applications might also require authentication from the same IdP, so after a user is authenticated once, the same SAML assertion carrying user and group information can be used to authorize the user access to the FortiGate Agentless VPN, as well as other applications.

To illustrate the communication between the user or browser, SP, and IdP:

**1.** The user initiates an Agentless VPN connection to the FortiGate. **2.** The FortiGate SP redirects the user to the SAML IdP. **3.** The user connects to the Microsoft log in page for the SAML authentication request. **4.** The SAML IdP authenticates the user and sends the SAML assertion containing the user and group within the SAML response. **5.** The browser forwards the SAML response to the FortiGate SP. If the user and group are allowed by the FortiGate, the user is allowed to access the application, in this case, connecting to Agentless VPN.

## Usage

There are many practical uses and applications for SAML authentication on the FortiGate. For example:

- Authentication for Agentless VPN

- Authentication for IPsec VPN (with compatible FortiClient endpoint 7.2.4 and above)

- Firewall authentication for firewall policy access

- Authentication for ZTNA

- Authentication for Explicit Proxy

- Authentication for Administrative Access

<!-- page 3433 -->

## Identity providers

FortiGate’s SAML SSO configurations can be integrated with any common Identity providers, such as Microsoft Entra ID, Okta, Google Workspace, Onelogin, and others. You can also use FortiAuthenticator as an identity provider with local or remote user integration, or as an IdP Proxy to other IdP providers.

For more information on using FortiAuthenticator, see the FortiAuthenticator Administration Guide and FortiAuthenticator Examples Guide.

## Response and assertion signing

For security purposes, FortiGate can perform signature verification for both the SAML response message and the SAML assertion carried inside the SAML response. This means that the SAML response must have a valid signature, and the SAML assertion must also have a valid signature. If the Identity Provider (IdP) provides an invalid signature, or fails to sign one of these, the FortiGate will reject the SAML response.

This check is disabled by default but can be enabled using the following configuration:

```
config user saml
    edit <name>
        set require-signed-resp-and-asrt {enable | disable}
    next
end
```

| **Option** | **Description** |
|---|---|
| `enable` | Both response and assertion must be signed and valid. |
| `disable` | At least one of response or assertion must be signed and valid (default). |

When disabled, the FortiGate performs a signature check using the following logic:

**1.** If the SAML response is missing signature, each SAML assertion must have a valid signature. **2.** If the SAML response signature is invalid, check fails. **3.** If the SAML response signature is valid, check the following: **a.** If the SAML assertion signature is missing, check passes. **b.** If the SAML assertion signature is invalid, check fails. **c.** If the SAML assertion signature is valid, check passes.

## Example

Some SAML IdPs defaults to signing the SAML assertions only. To increase security, you can enable signing both the SAML response and assertion to work natively with the FortiGate.

<!-- page 3434 -->

**To enable Sign SAML response and assertion in Microsoft Entra ID:**

**1.** Go to the *Microsoft Entra admin center*. **2.** Navigate to *Enterprise Applications*. **3.** Select your application. **4.** Go to *Single sign-on > SAML*. **5.** Scroll to *SAML Signing Certificate* and click *Edit* (the pencil icon). **6.** For *Signing Option*, choose *Sign SAML response and assertion*.

**7.** Click *Save*. For details, see Certificate signing options in a SAML token - Microsoft Entra ID | Microsoft Learn.

For other SAML IdP vendors, check the setting to enable signing both the SAML response and assertion.

If the SAML IdP vendor does not have a setting to sign both the SAML response and assertion, or fails to sign both even when configured, you can considering loosening up the requirement on the FortiGate per Response and assertion signing on page 3433.

## Configuring SAML SSO

SAML Single Sign-On (SSO) can be configured from the GUI or CLI. The configurations allow administrators to set up the FortiGate as a SAML Service Provider (SP) while inputting the necessary settings for the Identity Provider (IdP).

There are many use cases for applying SAML authentication, as explained in the SAML introduction. For each use case, the configuration steps vary slightly. In general, to successfully configure SAML authentication for an application, you will need to perform the following:

**1.** Obtain IdP configurations from the Identity Provider. This is outside the scope of the FortiGate. **2.** Create a Single Sign-On object in *User & Authentication > Single Sign-On*. **3.** Apply the FortiGate SP URLs to the IdP. **4.** Install appropriate IdP and SP certificates. **5.** Configure user group with the SSO object as member.

After these steps are completed, the user group object can be applied to whatever type of policy is applicable to the use case.

### Common SAML SSO settings

Configuring the IdP is outside the scope of this topic, but to successfully configure SAML on the FortiGate the following information must be obtained from the Identity Provider:

<!-- page 3435 -->

| **From IdP** | **Description** |
|---|---|
| Entity ID | The identifier URL for the IdP used to identify the issuer of the SAML response or assertion. |
| Assertion consumer service (ACS) URL | The ACS URL, sometimes called the Login URL, informs the SP and end user where to send the Login request to the IdP. |
| Single logout service URL | The Single logout service URL, sometimes called the Logout URL, informs the SP and end user where to send the Logout request to the IdP. |
| SAML Signing Certificate | The certificate used to sign the SAML response originating from the IdP. This must be trusted by the SP in order to verify the identity of the messages from the IdP. To upload a remote certificate from the IdP, follow the instructions in Remote certificate on page 4032. Starting in FortiOS 7.6.4, the SAML IdP must sign both the SAML assertion and response. See Identity providers on page 3433. |

At the same time, to complete the configurations on the IdP, it will require information about the SP from the FortiGate. The following describes the settings configured on the FortiGate, including the information needed for the IdP configuration.

**To configure the FortiGate SP settings for SSO in the GUI:**

**1.** Go to *User & Authentication > Single Sign-On* and click *Create new*. **2.** Configure the SP settings:

| **Setting** | **Description** |
|---|---|
| Name | Name of the SSO object. |
| Address | FQDN or IP address that clients will be connecting to. If this requires a non-standard port (eg. 443), specify the port in this format *<address>:<port>*. |
| Entity ID | The identifier URL for the SP used to identify the issuer of the SAML request. This URL must be provided to the IdP. Modifying the URL must be done in CLI. |
| Assertion consumer service URL | The ACS URL, sometimes referred to as the reply URL or the single sign- on URL, informs the IdP and end user the URL to send the SAML Assertion for login to. This URL must be provided to the IdP. Modifying the URL must be done in CLI. |
| Single logout service URL | The logout URL informs the IdP and end user the URL to send the request to logout to. This URL must be provided to the IdP. Modifying the URL must be done in CLI. |
| Certificate | The certificate used to sign the SAML messages originating from the SP to the IdP. This is typically an optional configuration. |

**3.** Click *Next*.

<!-- page 3436 -->

**4.** Configure the IdP settings:

| **Setting** | **Description** |
|---|---|
| Type | • *Fortinet Product*: If the IdP is a FortiAuthenticator or FortiTrust-ID, IdP configurations are simplified. See FortiAuthenticator Admin Guide > Authentication > SAML IdP for more information • *Custom*: If the IdP is any other vendor, or you want to configure each field manually, select this option. |

> **Fortinet Product setup**

| Address | Enter the address of the FortiAuthenticator or FortiTrust-ID that users will access to authenticate to the IdP. |
|---|---|
| Prefix | Enter the prefix specified by the FortiAuthenticator or FortiTrust-ID. |
| Certificate | Select the SAML Signing certificate from the IdP. If this is not yet uploaded, use the *Import* option to import the remote certificate. |

> **Custom setup**

| Entity ID | Input the Entity ID URL from the IdP. See Entity ID on page 3435. |
|---|---|
| Assertion consumer service URL | Input the ACS URL from the IdP. See Assertion consumer service (ACS) URL on page 3435. |
| Single logout service URL | Input the Single logout service URL from the IdP. See Single logout service URL on page 3435. |
| Certificate | Select the SAML Signing certificate from the IdP. If this is not yet uploaded, use the *Import* option to import the remote certificate. See SAML Signing Certificate on page 3435. |

> **Additional SAML Attributes**

| AD FS claim | This setting is only available after the initial SSO object has been configured. Enable this setting to select the attribute names based on Active Directory Federated Services (AD FS) claim types. |
|---|---|
| User claim type | Select the AD FS claim type that will be used to match the user within the SAML assertion statement. |
| Group claim type | Select the AD FS claim type that will be used to match the group within the SAML assertion statement. |
| Attribute used to identify users | Specify the name of the attribute for a user within the SAML assertion statement. This value is case sensitive. If AD FS claim is enabled, this field will be auto-populated to reflect the claim type. |
| Attribute used to identify groups | Specify the name of the attribute for a group within the SAML assertion statement. This value is case-sensitive. If AD FS claim is enabled, this field will be auto-populated to reflect the claim type. |

<!-- page 3437 -->

**5.** Click *Submit*.

**To configure the FortiGate SP settings for SSO in the CLI:**

```
config user saml
    edit <name>
        set adfs-claim [enable|disable]
        set cert {string}
        set clock-tolerance {integer}
        set digest-method [sha1|sha256]
        set entity-id {string}
        set group-claim-type [email|given-name|...]
        set group-name {string}
        set idp-cert {string}
        set idp-entity-id {string}
        set idp-single-logout-url {string}
        set idp-single-sign-on-url {string}
        set limit-relaystate [enable|disable]
        set reauth [enable|disable]
        set single-logout-url {string}
        set single-sign-on-url {string}
        set user-claim-type [email|given-name|...]
        set user-name {string}
    next
end
```

| **Setting** | **Description** |
|---|---|
| `adfs-claim` | See AD FS claim on page 3436. |
| `cert` | The SP certificate used to sign SAML messages. |
| `clock-tolerance` | A SAML assertion is only valid for a specific duration. When the FortiGate SP and the SAML IdP clocks are not in synchronization, use clock-tolerance to define the number of seconds that the skew in time is tolerated. The setting is only available in the CLI. |
| `digest-method` | The type of hash used to compute the hash value of the content of the SAML assertion. The setting is only available in the CLI. |
| `entity-id` | The SP Entity ID. |
| `group-claim-type` | Specify the group claim type when `adfs-claim` is enabled. |
| `group-name` | The attribute used to identify a group within the SAML assertion statement. |
| `idp-cert` | The SAML Signing certificate from the IdP. |
| `idp-entity-id` | The Entity ID from the IdP. |
| `idp-single-logout-url` | The Single logout service URL from the IdP. |
| `idp-single-sign-on-url` | The ACS URL, sometimes called the Login URL, from the IdP. |
| **Setting** | **Description** |
| `limit-relaystate` | Enable/disable limiting the relay-state parameter when it exceeds SAML 2.0 specification limits (80 bytes). The setting is only available in the CLI. |
| `reauth` | Enable/disable signaling the IdP to force user re-authentication. The SAML AuthnRequest is set to ForceAuthn=”true”. The setting is only available in the CLI. |
| `single-logout-url` | The Single logout service URL from the SP. |
| `single-sign-on-url` | The ACS URL, sometimes referred to as the reply URL or the single sign-on URL, from the SP. |
| `user-claim-type` | Specify the user claim type when `adfs-claim` is enabled. |
| `user-name` | The attribute used to identify a user within the SAML assertion statement. |

<!-- page 3438 -->

### Other SAML related global settings

### Authentication port

By default, the FortiGate listens on port 1003 for incoming authentication requests when traffic matches an identity based firewall policy. As a SAML SP with an identity based firewall policy configured for the SAML user group, the FortiGate will use the same port to listen for SAML authentication requests and redirect them to the IdP.

**To change the default port:**

```
config system global
    set auth-https-port <port>
end
```

### Configuring the user authentication setting

When the FortiGate receives an authentication request in an identity based firewall policy, the authentication daemon uses a local server certificate to secure the connection. The client making the authentication request must trust the certificate presented by the FortiGate that is acting as the TLS server.

In SAML authentication, when a user initiates traffic to the SP, the traffic matches the identity based firewall policy which triggers the authentication request to hit the authentication daemon. The server certificate used by the authentication daemon must be trusted by the user, otherwise they will receive a certificate warning. To avoid a certificate warning, use a custom certificate that the user trusts.

**To configure a custom certificate in the GUI:**

**1.** Go to *User & Authentication > Authentication Settings*. **2.** Set *Certificate* to the custom certificate. If the certificate is not available, click *Create* to create or import a new custom certificate.

<!-- page 3439 -->

The custom certificate's SAN field should have the FQDN or IP address from the SP URL.

**To configure a custom certificate in the CLI:**

```
config user setting
    set auth-cert <custom certificate name>
end
```

Alternatively, assigning a CA certificate allows the FortiGate to automatically generate and sign a certificate for the authentication daemon. This will override any assigned server certificate.

**To assign a CA certificate:**

**1.** Edit the user setting :

```
config user setting
    set auth-ca-cert <CA certificate name>
end
```

**2.** Go to *System > Certificates* and download the certificate. **3.** Install the certificate into the client’s certificate store.

## Agentless VPN with FortiAuthenticator as a SAML IdP

A FortiGate can act as a SAML service provider (SP) for Agentless VPN that requests authentication from a SAML identity provider (IdP), such as Entra ID, Okta, Fortinet’s FortiAuthenticator, or others. The following example shows the use of FortiAuthenticator as the IdP.

### Using FortiAuthenticator as an IdP

In this example, FortiGate AA is the inside firewall (172.16.200.101). The other FortiGate is the outside firewall that only does port forwarding from 172.16.116.151:55443 to 172.16.200.101:443. FortiGate AA is configured to allow full Agentless VPN access to the network in port2.

This Agentless VPN portal allows users from the user group *saml_grp* and SAML server *saml_test* to log in. The FortiAuthenticator acts as the SAML identity provider (IdP), while the FortiGate is the SAML SP. External users are directed to the FortiAuthenticator IdP login URL to authenticate.

The FortiAuthenticator in this example has the following configuration:

<!-- page 3440 -->

For a deep-dive into how to configure FortiAuthenticator as an IdP, including integration with Windows AD via LDAP for user authentication, see the FortiGate Agentless VPN with FortiAuthenticator as SAML IdP section in the FortiAuthenticator Examples Guide.

This example also demonstrates using FortiAuthenticator to act as a root CA to sign certificates for the SP, IdP, and Agentless VPN portal.

**To configure FortiGate AA as an SP:**

**1.** Create a new SAML server entry: **a.** Go to *User & Authentication > Single Sign-On* and click *Create New*. The single-sign on wizard opens. **b.** Enter a name (*saml_test*). The other fields will automatically populate based on the FortiGate's WAN IP and port.

<!-- page 3441 -->

Click the icon beside the *SP entity ID*, *SP single sign-on URL*, and *SP single* *logout URL* fields to copy the text.

**c.** Click *Next*. **d.** Enter the FortiAuthenticator IdP details:

| **IdP address** | 172.18.58.93:443 |
|---|---|
| **Prefix** | 43211234 |
| **IdP certificate** | REMOTE_Cert_1 |

**e.** Enter the additional SAML attributes that will be used to verify authentication attempts:

| **Attribute used to identify** **users** | users |
|---|---|
| **Attribute used to identify** **groups** | groupname |

The IdP must be configured to include these attributes in the SAML attribute statement. In FortiAuthenticator, this is configured in the *Assertion Attributes* section.

<!-- page 3442 -->

**f.** Click *Submit*. The following is created in the backend:

```
config user saml
    edit "saml_test"
        set cert "fgt_gui_automation"
        set entity-id "http://172.16.116.151:55443/remote/saml/metadata/"
        set single-sign-on-url "https://172.16.116.151:55443/remote/saml/login/"
        set single-logout-url "https://172.16.116.151:55443/remote/saml/logout/"
        set idp-entity-id "http://172.18.58.93:443/saml-idp/43211234/metadata/"
        set idp-single-sign-on-url "https://172.18.58.93:443/saml-idp/43211234/login/"
        set idp-single-logout-url "https://172.18.58.93:443/saml-idp/43211234/logout/"
        set idp-cert "REMOTE_Cert_1"
        set user-name "users"
        set group-name "groupname"
        set digest-method sha1
    next
end
```

**2.** Create the SAML group: **a.** Go to *User & Authentication > User Groups* and click *Create New*. **b.** Enter a name, *saml_grp*. **c.** In the *Remote Groups* table, click *Add*. **d.** In the *Remote Server* dropdown, select *saml_test* and click *OK*.

<!-- page 3443 -->

**e.** Click *OK*. The following is created in the backend:

```
config user group
    edit "saml_grp"
        set member "saml_test"
    next
end
```

**3.** Add the SAML group in the Agentless VPN settings: **a.** Go to *VPN > Agentless VPN Settings*. **b.** In the *Authentication/Portal Mapping* table, click *Create New*. **c.** For *Users/Groups*, click the *+* and select *saml_grp*. **d.** Select the *Portal* (*testportal1*). **e.** Click *OK*.

<!-- page 3444 -->

**f.** Click *Apply*. **4.** Configure the firewall policy: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Enter the following:

| **Incoming Interface** | ssl.root |
|---|---|
| **Outgoing Interface** | port2 |
| **Source** | all, saml_grp, saml_test |

**c.** Configure the other settings as needed. **d.** Click *OK*. **5.** On the client, log in with SAML using the Agentless VPN web portal. **6.** In FortiOS, go to *Dashboard > Agentless VPN Monitor* to expand to full view and verify the connection information. If the Agentless VPN Monitor is hidden, click *+* under the *Dashboard*, search for *Agentless VPN Monitor*, and add it to the display.

## IPsec VPN with SAML IdP

For information about configuring IPsec VPN with SAML IdP, see SAML-based authentication for FortiClient remote access VPNs on page 2918.

## Outbound firewall authentication with Microsoft Entra ID as a SAML IdP

In this example, users are managed through Microsoft Entra ID (formerly Azure Active Directory). The FortiGate is configured for SSO firewall authentication for outbound traffic, with authentication performed by the Microsoft Entra ID as a SAML identity provider (IdP).

The SAML interaction occurs as follows:

<!-- page 3445 -->

**1.** The user initiates web traffic to the internet. **2.** The FortiGate redirects to the local captive portal port (default is 1003), then redirects the user to the SAML IdP. **3.** The user connects to the Microsoft log in page for the SAML authentication request. **4.** The SAML IdP sends the SAML assertion containing the user and group. **5.** The browser forwards the SAML assertion to the SAML SP. **6.** If the user and group are allowed by the FortiGate, the user is allowed to access the internet.

In this example environment, a user is added in the Microsoft Entra ID belonging to the security group called Firewall.

- Username: John Locus

- User login: jlocus@azure.kldocs.com

- Group: Firewall (ID 62b699ce-4f80-48c0-846e-c1dfde2dc667)

The goal is to allow users in the Firewall group to access the internet after passing firewall authentication.

### Configuring the Microsoft Entra ID

The following Microsoft Entra ID configuration demonstrates how to add the FortiGate as an enterprise non-gallery application. This application provides SAML SSO connectivity to the Microsoft Entra IdP. Some steps are performed concurrently on the FortiGate.

This example is configured with an Microsoft Entra ID free-tier directory. There may be limitations to managing users in Azure in this tier that are not limited in other tiers. Consult the Microsoft Entra ID documentation for more information.

There are three steps to configure the Microsoft Entra ID:

**1.** Create a new enterprise application. **2.** Configure the SAML SSO settings on the application and FortiGate. **3.** Assign Microsoft Entra ID users and groups to the application.

**To create a new enterprise application:**

**1.** Log in to the Azure portal. **2.** In the Azure portal menu, click *Microsoft Entra ID*. **3.** In the left-side menu go *Manage > Enterprise applications*. **4.** Click *New application*.

<!-- page 3446 -->

**5.** Click *Create your own application*.

**6.** Enter a name for the application (*SAML-FW-Auth*) and select *Integrate any other application you don't find* *in the gallery (Non-gallery)*.

**7.** Click *Create*.

**To configure the SAML SSO settings on the application and FortiGate:**

This procedure requires going back and forth between Azure and the FortiGate GUI. Leave the FortiGate GUI open for the entire procedure.

**1.** On the *Overview* page for your new application, go to *Manage > Single sign-on* and select *SAML* as the single sign-on method.

<!-- page 3447 -->

**2.** The *Basic SAML Configuration* section in Azure describes the SAML SP entity and links that Azure will reference. Configure these settings on the FortiGate by creating a new SAML server object and defining the SP address. The SP (IP or FQDN) address should be accessible by the user who is authenticating against the firewall. The port used should match the port used by the FortiGate firewall authentication captive portal. By default, this is port 1003 for HTTPS. A captive portal does not need to be configured separately. **a.** Go to *User & Authentication > Single Sign-On* and click *Create New*. **b.** Enter a *Name* for the SAML object, *Entra-ID-SAML*. **c.** Enter the *SP address*, *10.1.0.1:1003*. The three SP URLs are automatically populated.

**3.** In Azure on the *Set up Single Sign-On with SAML* page, copy the following URLs from the FortiGate to the *Basic SAML Configuration* section:

| **From FortiGate** | **To Azure field** |
|---|---|
| *Entity ID* (http://10.1.0.1:1003/remote/saml/metadata/) | *Identifier (Entity ID)*, set to *Default* |
| *Assertion consumer service URL* (https://10.1.0.1:1003/remote/saml/login/) | *Reply URL* and *Sign on URL* |
| **From FortiGate** | **To Azure field** |
| *Single logout service URL* (https://10.1.0.1:1003/remote/saml/logout/) | *Logout URL* |

<!-- page 3448 -->

**4.** Click *Save*.

**5.** Under the *SAML Signing Certificate* section, download the Base64 certificate.

**6.** Import the certificate from Azure on the FortiGate as the IdP certificate: **a.** Go to *System > Certificates* and click *Create/Import > Remote Certificate*. **b.** Upload the certificate from Azure and click *OK*. The new certificate appears under the *Remote* *Certificate* section with the name *REMOTE_Cert_(N)*. **c.** Optionally, rename the certificate in the CLI to give it a more recognizable name:

```
config vpn certificate remote
    rename REMOTE_Cert_3 to ENTRA_ID_SAML_FW
end
```

**7.** In the *Set up <application name*> section, copy the URLs from Azure to the FortiGate in the *IdP Details* section:

**a.** On the FortiGate, click *Next*. **b.** For *IdP type*, select *Custom* and copy the following from Azure to the corresponding field:

| **From Azure** | **To FortiGate field** |
|---|---|
| *Microsoft Entra Identifier* | *Entity ID* |
| *Login URL* | *Assertion consumer service URL* |
| *Logout URL* | *Single logout service URL* |

**c.** For *Certificate*, select the remote certificate imported earlier. **8.** In Azure, edit the *User Attributes & Claims* section. The attributes are returned in the SAML assertion, which the FortiGate uses to verify the user and group. Configuring group matching is optional.

<!-- page 3449 -->

**a.** Click *Add new claim*, name it *username*, and set the *Source attribute* to *user.displayname*. The source attribute can be any of the related username fields. The value of the username returned to the FortiGate will be used in logs and monitors to identify the user. **b.** Click *Save*. **c.** Click *Add a group claim* and in the *Group Claims* pane, select *All groups*. **d.** In *Advanced Options*, select *Customize the name of the group claim*. Set the name to *group*.

**e.** Click *Save*. The *User Attributes & Claims* section displays the update settings.

**9.** On the FortiGate, update the *Additional SAML Attributes* section with the username and group created in Azure: **a.** For *Attribute used to identify users*, enter *username*. **b.** For *Attribute used to identify groups*, enter *group*.

<!-- page 3450 -->

**c.** Click *Submit*.

**To assign Microsoft Entra users and groups to the application:**

**1.** In Azure, go to the application's *Overview* page. **2.** Go to *Manage > Users and groups* and click *Add user/group*. **3.** Click *Users* to select the users or groups (*John Locus* is selected in this example). **4.** Click *Assign* to add the assignment.

### Configuring the FortiGate

The user group, user authentication settings, and firewall policies must be configured on the FortiGate.

<!-- page 3451 -->

### Configuring the user group

A user group named *Azure-FW-Auth* is created with the member *Entra-ID-SAML*.

Configuring group matching is optional, and the *Object ID* from Azure is needed for the `config match` settings. In the Azure default directory, go to *Manage > Groups* and locate the *Object ID* for the *Firewall* group.

**To configure the user group:**

```
config user group
    edit "Azure-FW-Auth"
        set member "Entra-ID-SAML"
        config match
            edit 1
                set server-name "Entra-ID-SAML"
                set group-name "62b699ce-4f80-48c0-846e-c1dfde2dc667"
            next
        end
    next
end
```

### Configuring the user authentication setting

When a user initiates traffic, the FortiGate will redirect the user to the firewall authentication captive portal before redirecting them to the SAML IdP portal. After the SAML IdP responds with the SAML assertion, the user is again redirected to the firewall authentication captive portal. If the firewall portal’s certificate is not trusted by the user, they will receive a certificate warning. Use a custom certificate that the user trusts to avoid the certificate warning.

**To configure a custom certificate:**

**1.** Go to *User & Authentication > Authentication Settings*. **2.** For *Certificate*, select the custom certificate. The custom certificate’s SAN field should have the FQDN or IP from the SP URL.

<!-- page 3452 -->

Alternatively, assigning a CA certificate allows the FortiGate to automatically generate and sign a certificate for the portal page. This will override any assigned server certificate. In this example, the built-in Fortinet_CA_SSL is used.

**To assign a CA certificate:**

**1.** Edit the user setting:

```
config user setting
    set auth-ca-cert "Fortinet_CA_SSL"
end
```

**2.** Go to *System > Certificates* and download the certificate. **3.** Install the certificate into the client’s certificate store.

### Configuring the firewall policies

Firewall policies must be configured to apply user authentication and still allow users behind the FortiGate to access the Microsoft log in portal without authentication.

**To configure the firewall policies:**

**1.** Configure a policy to allow traffic to the Microsoft Azure internet service: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Enter the following:

| **Name** | *LAN-to-AuthPortal* |
|---|---|
| **Incoming Interface** | *port3* |
| **Outgoing Interface** | *Underlay* |
| **Source** | *all* |
| **Destination** | *Microsoft-Azure* (under *Internet Service*) |
| **Schedule** | *always* |
| **Service** | *ALL* |
| **Action** | *ACCEPT* |
| **NAT** | Enable and select *NAT*. |
| **Log Allowed Traffic** | Enable and select *All Sessions*. |

**c.** Configure the other settings as needed. **d.** Click *OK*. **2.** Configure a policy to apply user authentication:

<!-- page 3453 -->

**a.** Click *Create New* and enter the following:

| **Name** | *LAN-auth-policy* |
|---|---|
| **Incoming Interface** | *port3* |
| **Outgoing Interface** | *Underlay* |
| **Source** | *all*, *Azure-FW-Auth* |
| **Destination** | *all* |
| **Schedule** | *always* |
| **Service** | *ALL* |
| **Action** | *ACCEPT* |
| **NAT** | Enable and select *NAT*. |
| **Log Allowed Traffic** | Enable and select *All Sessions*. |

**b.** Configure the other settings as needed. **c.** Click *OK*.

### Connecting from the client

When the client connects to the internet from a browser, they will be redirected to the Microsoft log in page to authenticate against the Microsoft Entra ID. The FortiGate’s authentication portal certificate should be installed on the client.

**To connect from the client:**

**1.** On the client, open a browser (such as Firefox) and go to a website. The user is redirected to the Microsoft log in page. **2.** Enter the user credentials.

**3.** If the log in attempt is successful, the user is allowed to access the internet

<!-- page 3454 -->

### Viewing logs and diagnostics

To verify user logins, go to the *Dashboard > Assets & Identities* and expand the *Firewall Users* widget, or enter the following in the CLI:

```
# diagnose firewall auth list
10.1.0.100, John Locus
        src_mac: 02:09:0f:00:03:03
        type: fw, id: 0, duration: 152, idled: 7
        expire: 292, allow-idle: 300
        server: Entra-ID-SAML
        packets: in 2097 out 932, bytes: in 2208241 out 143741
        group_id: 2
        group_name: Azure-FW-Auth
----- 1 listed, 0 filtered ------
```

To verify user login logs, go to *Log & Report > System Events* and select the *User Events* card, or enter the following in the CLI:

```
# execute log filter category event
# execute log filter field subtype user
# execute log display
17 logs found.
10 logs returned.
7: date=2021-09-30 time=09:49:25 eventtime=1633020565577584390 tz="-0700" logid="0102043039"
type="event" subtype="user" level="notice" vd="root" logdesc="Authentication logon"
srcip=10.1.0.100 user="John Locus" authserver="Entra-ID-SAML" action="auth-logon" status="logon"
msg="User John Locus added to auth logon"
8: date=2021-09-30 time=09:49:25 eventtime=1633020565577075629 tz="-0700" logid="0102043008"
type="event" subtype="user" level="notice" vd="root" logdesc="Authentication success"
srcip=10.1.0.100 dstip=10.1.0.1 policyid=11 interface="port3" user="John Locus" group="Azure-FW-
Auth" authproto="HTTPS(10.1.0.100)" action="authentication" status="success" reason="N/A"
msg="User John Locus succeeded in authentication"
```

If user authentication is successful in Microsoft Entra ID, but their group does not match the one defined in the FortiGate user group, the user will receive a *Firewall Authentication Failed* message in the browser. A log is also recorded:

```
# execute log filter category event
# execute log filter field subtype user
# execute log display
1: date=2021-09-30 time=10:39:35 eventtime=1633023575381139214 tz="-0700" logid="0102043009"
type="event" subtype="user" level="notice" vd="root" logdesc="Authentication failed"
srcip=10.1.0.100 dstip=10.1.0.1 policyid=11 interface="port3" user="Adam Thompson" group="N/A"
authproto="HTTPS(10.1.0.100)" action="authentication" status="failure" reason="No matched SAML
user or group name in auth resp" msg="User Adam Thompson failed in authentication"
```

If a user receives the following error message, this means the user is not assigned to the enterprise application *SAML-FW-Auth* in Azure.

<!-- page 3455 -->

**To troubleshoot SAML issues:**

```
# diagnose debug application samld -1
# diagnose debug enable
```

## SAML authentication in a proxy policy

SAML user authentication can be used in explicit web proxies and transparent web proxies with the FortiGate acting as a SAML SP. SAML can be used as an authentication method for an authentication scheme that requires using a captive portal.

<!-- page 3456 -->

### Topology

In this configuration, SAML authentication is used with an explicit web proxy. The IdP is a Windows 2016 server configured with ADFS. The LDAP and IdP servers are on the same server. The LDAP server is used as the user backend for the IdP to perform authentication; however, they are not required to be on the same server.

The authentication and authorization flow is as follows:

**1.** The client opens a browser and visits https://www.google.com. **2.** The browser is redirected by the web proxy the captive portal. **3.** The request is redirected to the IdP's sign-in page. **4.** If the user signs in, the IdP authenticates the user and sends back a SAML assertion message to the user's browser with the user group information. **5.** The browser forwards the SAML assertion response as a HTTP POST to the FortiGate SAML assertion consumer service URL (https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/login/). **6.** If the FortiGate authentication scheme has a user database configured, the FortiGate will query the LDAP server for the user group information and ignore the user group information from the SAML message. **7.** The user group information is returned. The FortiGate matches the user group information against the LDAP group in the proxy policy group settings. If there is a match, the request is authorized and the proxy policy is matched. **8.** If all policy criteria match successfully, then the webpage is returned to the client.

<!-- page 3457 -->

**To configure SAML authentication with an explicit web proxy:**

**1.** Enable the web proxy:

```
config web-proxy explicit
    set status enable
    set http-incoming-port 8080
end
```

**2.** Enable the proxy captive portal:

```
config system interface
    edit "port10"
        set vdom "vdom1"
        set ip 10.1.100.1 255.255.255.0
        set allowaccess ping https ssh snmp http telnet
        set type physical
        set explicit-web-proxy enable
        set explicit-ftp-proxy enable
        set proxy-captive-portal enable
        set snmp-index 12
    next
end
```

**3.** Configure the LDAP server:

```
config user ldap
    edit "ldap-10.1.100.198"
        set server "10.1.100.198"
        set cnid "cn"
        set dn "dc=myqalab,dc=local"
        set type regular
        set username "cn=fosqa1,cn=users,dc=myqalab,dc=local"
        set password ************
        set group-search-base "dc=myqalab,dc=local"
    next
end
```

**4.** Configure the user group:

```
config user group
    edit "ldap-group-saml"
        set member "ldap-10.1.100.198"
    next
end
```

**5.** Configure SAML:

```
config user saml
    edit "saml_user"
        set cert "Fortinet_CA_SSL"
        set entity-id "https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/metadata/"
        set single-sign-on-url "https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/login/"
        set single-logout-url "https://fgt9.myqalab.local:7831/XX/YY/ZZ/saml/logout/"
        set idp-entity-id "http://MYQALAB.LOCAL/adfs/services/trust"
        set idp-single-sign-on-url "https://myqalab.local/adfs/ls"
        set idp-single-logout-url "https://myqalab.local/adfs/ls"
        set idp-cert "REMOTE_Cert_4"
        set digest-method sha256
        set adfs-claim enable
        set user-claim-type name
        set group-claim-type group
    next
end
```

<!-- page 3458 -->
**6.** Configure the authentication scheme, rule, and setting:

```
config authentication scheme
    edit "saml"
        set method saml
        set saml-server "saml_user"
        set user-database "ldap-10.1.100.198"
    next
end
config authentication rule
    edit "saml"
        set srcaddr "all"
        set active-auth-method "saml"
    next
end
config authentication setting
    set captive-portal "fgt9.myqalab.local"
end
```

**7.** Configure the proxy policy:

```
config firewall proxy-policy
    edit 3
        set proxy explicit-web
        set dstintf "port9"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set groups "ldap-group-saml"
        set utm-status enable
        set profile-protocol-options "protocol"
        set ssl-ssh-profile "deep-custom"
        set av-profile "av"
    next
end
```

<!-- page 3459 -->
When a user goes to www.google.com in a browser that is configured to use the FortiGate as a proxy, the IdP sign-in page appears.

**Sample log**

```
7: date=2021-03-16 time=21:11:19 eventtime=1615954279072391030 tz="-0700" logid="0000000010"
type="traffic" subtype="forward" level="notice" vd="vdom1" srcip=10.1.100.143 srcport=53544
srcintf="port10" srcintfrole="undefined" dstcountry="United States" srccountry="Reserved"
dstip=173.194.219.99 dstport=443 dstintf="port9" dstintfrole="undefined" sessionid=1751272387
service="HTTPS" wanoptapptype="web-proxy" proto=6 action="accept" policyid=3 policytype="proxy-
policy" poluuid="052ae158-7d40-51eb-c1d8-19235c4500c2" trandisp="snat" transip=172.16.200.1
transport=14844 duration=268 user="test1@MYQALAB.local" group="ldap-group-saml" authserver="ldap-
10.1.100.198" wanin=345633 rcvdbyte=345633 wanout=13013 lanin=5098 sentbyte=5098 lanout=340778
appcat="unscanned"
```

## SAML authentication in a proxy policy using SCIM

The existing SCIM client support extends to authentication scheme using SAML, allowing `scim-client` to be used as `user-database`.

```
config authentication scheme
    edit <name>
        set method saml
        set saml-server <string>
        set user-database <Authentication server name>
    next
end
```

<!-- page 3460 -->
### Example

In this example, FortiGate is configured as the SCIM server Service Provider (SP), and FortiAuthenticator is configured as the SCIM client Identity Provider (IdP). Two groups are configured on FortiAuthenticator: `scim_` `group` and `scim_group2`. The `scim_group` contains one user: `example@fortinet-us.com`.

Upon successful configuration, users and groups are provisioned on FortiGate. This setup can leverage SAML to provide access to authenticated users when using explicit web proxy policy.

Ensure the IdP root CA is imported into the FortiGate. Without this, the FortiGate will be unable to verify the IdP server certificate during the synchronization of SCIM client user information. In this example, we are using FortiAuthenticator as the IdP, and after importing, the FortiAuthenticator root certificate is referred to as `REMOTE_Cert_2` in the FortiGate.

**To configure SAML authentication using SCIM with an explicit web proxy in the GUI:**

**1.** Configure FortiGate as an SCIM server: **a.** Allow SCIM access on an interface: **i.** Go to *Network > Interfaces* and edit the interface. **ii.** In the *Administrative Access* section, select *SCIM*.

**iii.** Click *OK*. **b.** Configure SCIM client entries: **i.** Go to *User & Authentication > SCIM Clients*. **ii.** Click *Create New*. **iii.** Set *Status* to *Enabled*, enter a *Name*, then configure the remaining settings as needed.

<!-- page 3461 -->

**iv.** Click *OK*. **2.** Configure FortiAuthenticator as an SCIM client: **a.** On FortiAuthenticator, use your admin account to log in. **b.** Click *Authentication > SCIM > Service Provider*. **c.** Click *Create New*. **d.** Configure the following settings:

| **Field** | **Value** |
|---|---|
| **Name** | Test-SCIM |
| **SCIM endpoint** | https://172.16.200.6:44559/fac-scim/scim/v2 |
| **Access token** | ******** |

**e.** Configure the remaining settings as required. **f.** Click *Save*. **g.** Once the setting is saved, double-click the newly created entry to open the settings pane, and click *Sync* to automatically add existing users to the SCIM server. See Service providers for more information.

The SCIM endpoint and access token must match the `base-url` and `secret` respectively, as configured on the FortiGate. Furthermore, an initial synchronization is necessary to commence provisioning for the first time. However, when alterations to identities occur in the IdP, including creation, updating, and deletion, these changes are automatically synchronized with SP in accordance with the SCIM protocol.

**3.** In the CLI, verify whether users and groups are provisioned on the FortiGate:

```
# diagnose test scim list-users fac-scim
example@fortinet-us.com
total:1
# diagnose test scim list-groups fac-scim
displayName
                externalId
scim_group
                1
scim_group2
                2
total:2
# diagnose test scim get-user fac-scim example@fortinet-us.com
schemas num: 1
        [0]:schema: 1
id: user_2
userName: example@fortinet-us.com
externalId: local3
name:
meta: resourceType:User, created:2025-05-27T22:54:15Z, lastModified:2025-05-29T18:11:20Z,
location:https://172.16.200.6/fac-scim/scim/v2//Users/user_2,version: 1.0
emails num: 0
groups num:1
        groups[0]: value:group_3, $ref:https://172.16.200.6/fac-scim/scim/v2//Groups/group_3,
display:scim_group
Active: 1
index: 0
```

<!-- page 3462 -->
For brevity, only the commands relevant to this enhancement are included. See SAML on page 3432 for more information about configuring SP and IdP.

**4.** Configure an authentication scheme and authentication rule to use `scim-client` as a `user-database`: **a.** Go to *Policy & Objects > Authentication* and select *Authentication Schemes*. **b.** Click *Create New > Authentication Scheme*. **c.** Configure the following settings:

| **Field** | **Value** |
|---|---|
| **Name** | saml |
| **Method** | SAML |
| **SAML SSO server** | test_example_saml |
| **User database** | fac-scim |

**d.** Click *OK*.

**e.** Click *Create New > Authentication Rule*. **f.** Configure the following settings:

<!-- page 3463 -->

| **Field** | **Value** |
|---|---|
| **Name** | saml |
| **Source Address** | all |
| **Authentication Scheme** | Enabled; saml |

**g.** Click *OK*. **5.** Configure the user group: **a.** Go to *User & Authentication > User Groups*. **b.** Click *Create New*. **c.** Enter the name `saml`. **d.** Set *Type* to *Firewall*. **e.** Under *Remote groups*, click *Add*. **f.** Select `test_example_saml` from the drop-down menu **g.** Click *OK* to save the Remote Group. **h.** Click *OK* to save the User Group. **6.** Enable the web proxy: **a.** Go to *Network > Explicit Proxy*. **b.** Enable *Explicit Web Proxy*. **c.** Click *Apply* to save the setting. **7.** Apply SAML authentication using SCIM with an explicit web proxy: **a.** Go to *Policy & Objects > Proxy Policy*. **b.** Click *Create new*. **c.** Configure the following settings:

| **Field** | **Value** |
|---|---|
| **Name** | saml |
| **Type** | Explicit Web |
| **Outgoing Interface** | port3 |
| **Source** | Address: all User: saml |
| **Destination** | all |
| **Schedule** | Always |
| **Service** | webproxy |
| **Action** | Accept |
| **Log Allowed Traffic** | Enabled; All Sessions |

When a user goes to www.fortinet.com in a browser that is configured to use the FortiGate as a proxy, the authentication window will pop-up in the browser.

<!-- page 3464 -->

After entering user credentials and successfully passing authentication, the Fortinet page opens successfully.

Log are displayed in *Log & Report*.

<!-- page 3465 -->

**To configure SAML authentication using SCIM with an explicit web proxy in the CLI:**

**1.** Configure FortiGate as an SCIM server: **a.** Allow SCIM access on an interface:

```
config system interface
    edit port3
        append allowaccess scim
    next
end
```

**b.** Configure SCIM client entries:

```
config user scim
    edit "fac-scim"
        set status enable
        set base-url "https://172.16.200.6/fac-scim/scim/v2/"
        set auth-method base
        set secret **********
        set certificate REMOTE_Cert_2
        set client-identity-check disable
    next
end
```

**2.** Configure FortiAuthenticator as an SCIM client: **a.** On FortiAuthenticator, use your admin account to log in. **b.** Click *Authentication > SCIM > Service Provider*. **c.** Click *Create New*. **d.** Configure the following settings:

| **Field** | **Value** |
|---|---|
| **Name** | Test-SCIM |
| **SCIM endpoint** | https://172.16.200.6:44559/fac-scim/scim/v2 |
| **Access token** | ******** |

**e.** Configure the remaining settings as required. **f.** Click *Save*. **g.** Once the setting is saved, double-click the newly created entry to open the settings pane, and click *Sync* to automatically add existing users to the SCIM server. See Service providers for more information.

The SCIM endpoint and access token must match the `base-url` and `secret` respectively, as configured on the FortiGate. Furthermore, an initial synchronization is necessary to commence provisioning for the first time. However, when alterations to identities occur in the IdP, including creation, updating, and deletion, these changes are automatically synchronized with SP in accordance with the SCIM protocol.

**3.** Verify whether users and groups are provisioned on the FortiGate:

<!-- page 3466 -->

```
# diagnose test scim list-users fac-scim
example@fortinet-us.com
total:1
# diagnose test scim list-groups fac-scim
displayName
                externalId
scim_group
                1
scim_group2
                2
total:2
# diagnose test scim get-user fac-scim example@fortinet-us.com
schemas num: 1
        [0]:schema: 1
id: user_2
userName: example@fortinet-us.com
externalId: local3
name:
meta: resourceType:User, created:2025-05-27T22:54:15Z, lastModified:2025-05-29T18:11:20Z,
location:https://172.16.200.6/fac-scim/scim/v2//Users/user_2,version: 1.0
emails num: 0
groups num:1
        groups[0]: value:group_3, $ref:https://172.16.200.6/fac-scim/scim/v2//Groups/group_3,
display:scim_group
Active: 1
index: 0
```

For brevity, only the commands relevant to this enhancement are included. See SAML on page 3432 for more information about configuring SP and IdP.

**4.** Configure an authentication scheme and authentication rule to use `scim-client` as a `user-database`:

```
config authentication scheme
    edit "saml"
        set method saml
        set saml-server "test_example_saml"
        set user-database "fac-scim"
    next
end
config authentication rule
    edit "saml"
        set srcaddr "all"
        set active-auth-method "saml"
    next
end
```

**5.** Configure the user group:

```
  config user group
     edit "ldap-group-saml"
         set member "ldap-10.1.100.198"
    next
end
```

<!-- page 3467 -->
**6.** Enable the web proxy:

```
config web-proxy explicit
    set status enable
    set http-incoming-port 8080
end
```

**7.** Apply SAML authentication using SCIM with an explicit web proxy:

```
config firewall proxy-policy
   edit 1
        set name "saml"
        set proxy explicit-web
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set groups "saml"
    next
end
```

When a user goes to www.fortinet.com in a browser that is configured to use the FortiGate as a proxy, the authentication window will pop-up in the browser.

After entering user credentials and successfully passing authentication, the Fortinet page opens successfully.

<!-- page 3468 -->

Log are displayed in *Log & Report*.

## Local entries for SAML users

FortiOS supports SAML users when configuring local users, expanding its ability to define individual remote users for policy enforcement.

Administrators can create local entries for SAML users, enabling precise, user-specific control in both firewall policies and agentless VPNs. This streamlines policy management and enhances flexibility for environments using SAML authentication.

A working SAML IdP connection must already be configured.

<!-- page 3469 -->

**To configure a local SAML user in the GUI:**

**1.** Go to *User & Authentication > Single Sign-On* and confirm that a SAML IdP connection is configured. See SAML for more information. **2.** Go to *User & Authentication > User Definition* and click *Create New*.

**3.** Select *SAML User*, then click *Next*. **4.** Enter a *Username* and select a *SAML SSO Server*, then click *Next*.

**5.** Optionally, enable and configure *Two-factor Authentication*, then click *Next*. **6.** Add the SAML user to a local user group, then click *Submit*.

<!-- page 3470 -->

**To configure a local SAML user in the CLI:**

**1.** Make sure that a SAML server is configure:

```
show user saml
   edit "FW-saml-fac"
        set entity-id "http://10.1.100.7:1000/metadata/"
        set single-sign-on-url "https://10.1.100.7:1003/saml/acs"
        set single-logout-url "https://10.1.100.7:1003/saml/sls"
        set idp-entity-id "http://10.1.100.195/saml-idp/77778888/metadata/"
        set idp-single-sign-on-url "https://10.1.100.195/saml-idp/77778888/login/"
        set idp-single-logout-url "https://10.1.100.195/saml-idp/77778888/logout/"
        set idp-cert "REMOTE_Cert_2"
        set user-name "username"
        set group-name "group"
        set digest-method sha1
    next
end
```

**2.** Configure the local user as a SAML user, and map them to the SAML user:

```
config user local
    edit "facusr"
        set type saml
        set saml-server "FW-saml-fac"
    next
end
```

**3.** Optionally, add the user to a group:

```
config user group
    edit "local-saml-group"
        set member "facusr"
    next
end
```

### Verification

**To test the local SAML user on an agentless VPN portal in the GUI:**

**1.** Add the user to an agentless VPN portal mapping: **a.** Go to *VPN > Agentless VPN Settings*. **b.** In the *Authentication/Portal Mapping* table click *Create New*. **c.** Set *Users/Groups* to the SAML user. The user group that the SAML user was added to could also be used. **d.** Set *Portal* to *web-access*.

<!-- page 3471 -->

**e.** Click *OK*. **f.** Click *Apply*. **2.** On a client PC, connect to the agentless VPN portal and enter valid SAML user credentials for authentication to access the portal page. **3.** On the FortiGate, check the connection in the FortiView VPN widget.

**To test the local SAML user on an agentless VPN portal in the CLI:**

**1.** Add the user to an agentless VPN portal mapping:

```
config vpn ssl settings
    config authentication-rule
        edit 1
            set users "facusr"
            set portal "web-access"
        next
    end
end
```

The user group that the SAML user was added to could also be used:

```
config vpn ssl settings
    config authentication-rule
        edit 1
            set groups "local-saml-group"
        next
    end
end
```

**2.** On a client PC, connect to the agentless VPN portal and enter valid SAML user credentials for authentication to access the portal page. **3.** On the FortiGate, check the connection:

```
# get vpn ssl monitor
Agentless VPN Login Users:
|Index|User
             |Group|Auth Type|Idle-Timeout|Auth-Timeout|From
                                                                   |HTTP in/out|HTTPS
in/out|Two-factor Auth|
|0|
      facuser|N/A
                   |256(1)|273|28772
                                                      |10.1.100.188|0/0|0/0|0|
```

<!-- page 3472 -->
**To test the local SAML user used in a policy in the CLI:**

**1.** Add the user to a firewall policy:

```
config firewall policy
    edit 2
        set users "facusr"
    next
end
```

The user group that the SAML user was added to could also be used:

```
config firewall policy
    edit 2
        set groups "local-saml-group"
    next
end
```

**2.** On a client PC, use a browser to connect to an external website. The browser will redirect to the IdP login screen for authentication. **3.** Enter valid SAML user credentials for authentication. After successful authentication, the browser reroutes to the external website. **4.** On the FortiGate, check the list of authenticated users:

```
# diagnose firewall auth list
10.1.100.188, facuser
        src_mac: 00:0c:29:44:be:b9
        type: fw, id: 0, duration: 63, idled: 12
        expire: 237
        flag(804): hard no_idle
        server: FW-saml-fac
        packets: in 29 out 39, bytes: in 12594 out 4409
        user_id: 16777229
        group_id:
        group_name:
----- 1 listed, 0 filtered ------
```

## Per-Session SAML authentication logging and logout support for ZTNA and expli...

FortiGate supports per-session SAML authentication logging for identical usernames from the same IP address for proxy policies, which are used with ZTNA and explicit proxy configurations. When session-based authentication with cookies is enabled and SAML is configured, with the added session logout option enabled, ZTNA and explicit proxy users can log out individually from each browser session.

The FortiGate configured as SAML Service Provider (SP) generates a unique logout URL for the individual user or session that can be used to sign the user out from both the SP and the SAML Identity Provider (IdP). The SAML single signout flow between client, SP (FortiGate), and IdP is as follows:

<!-- page 3473 -->

**1.** The client uses the SP single-logout-url configured on the FortiGate to send a logout request to the FortiGate as SP. **2.** The FortiGate logs out of the local user corresponding to the SAML assertion and returns a unique IdP logout URL to the client. **3.** The client uses this unique IdP logout URL to send a logout request to the IdP. **4.** When the session has been logged out on the IdP, the FortiGate receives a SAML logout response.

The `session-logout` option in the proxy policy authentication rule can be enabled to turn on additional session tracking to support SAML single sign out:

```
config authentication rule
    edit < name >
        …
        set ip-based disable
        set active-auth-method < auth_method >
        set web-auth-cookie enable
        …
        set session-logout enable
    next
end
```

By default, `session-logout` is disabled. The option is only available when the following conditions are satisfied:

**1.** Session-based authentication is enabled (`set ip-based disable`). **2.** Device certificate as authentication cookie is enabled (`set web-auth-cookie enable`). **3.** SAML authentication is used: **a.** `set active-auth-method` refers to an authentication scheme using SAML. **b.** SAML configuration for SP and IdP are validly configured on the FortiGate. See SAML on page 3432.

### Example

This example demonstrates an explicit proxy configuration using SAML SSO authentication with `session-logout` enabled to enable session tracking, required for SAML single sign out.

**To configure a SAML server and SAML user group:**

```
  config user saml
     edit "saml"
         set cert "Fortinet_CA_SSL"
         set entity-id "http://192.0.2.1/remote/saml/metadata/"
         set single-sign-on-url "https://192.0.2.1:7831/remote/saml/login"
         set single-logout-url "https://192.0.2.1:7831/remote/saml/logout"
         set idp-entity-id "http://198.51.100.1/saml-idp/saml/metadata/"
         set idp-single-sign-on-url "https://198.51.100.1/saml-idp/saml/login/"
         set idp-single-logout-url "https://198.51.100.1/saml-idp/saml/logout/"
         set idp-cert "SAML"
         set user-name "Username"
         set group-name "Group"
         set digest-method sha1
    next
end
  config user group
     edit "saml_group"
         set member "saml"
     next
  end
```

<!-- page 3474 -->
The `single-logout-URL` of `https://192.0.2.1:7831/remote/saml/logout` will be used by the client to initiate SAML single sign out.

**To configure the authentication rule and scheme to match the new SAML server:**

```
config authentication rule
    edit "saml_rule"
        set srcaddr "all"
        set ip-based disable
        set active-auth-method "saml_scheme"
        set web-auth-cookie enable
        set cors-stateful enable
        set cors-depth 8
        set session-logout enable
    next
end
config authentication scheme
    edit "saml_scheme"
        set method saml
        set saml-server "saml"
    next
end
```

**To enable user group authentication in a firewall proxy-policy:**

```
config firewall proxy-policy
    edit 1
        set proxy explicit-web
        set dstintf "port3"
        set srcaddr "all"
        set dstaddr "all"
        set service "webproxy"
        set action accept
        set schedule "always"
        set logtraffic all
        set groups "saml_group"
        set ssl-ssh-profile "deep-custom"
    next
end
```

<!-- page 3475 -->
**To test SAML session tracking and single sign out :**

**1.** On a client PC, access one website (website 1) from one web browser (browser 1) and access another web site (website 2) from another web browser (browser 2). The FortiGate will record user information from different browsers with the same IP address. **2.** The SAML IdP will present an authentication page when accessing website 1 from browser 1. Enter your username and password in the authentication page. Observe website 1 load as expected. **3.** The SAML IdP will present an authentication page when accessing website 2 from browser 2. Enter your username and password in the authentication page. Observe website 2 load as expected. **4.** In the CLI, check the WAD user list

```
# diagnose wad user list
ID: 2, VDOM: vdom1, IPv4: 10.1.100.52
  user name
              : samluser
  worker
              : 22
  duration
              : 40
  auth_type
              : Session
  auth_method : SAML
  pol_id
              : 1
  g_id
              : 10
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=461676 bytes_out=5421390
  WAN:
    bytes_in=5331093 bytes_out=597696
ID: 3, VDOM: vdom1, IPv4: 10.1.100.52
  user name
              : samluser
  worker
              : 22
  duration
              : 12
  auth_type
              : Session
  auth_method : SAML
  pol_id
              : 1
  g_id
              : 10
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=33402 bytes_out=2253163
  WAN:
    bytes_in=2238161 bytes_out=81347
```

Observe two sets of user information entries corresponding to the two SAML authenticated sessions. **5.** Go to *Dashboard > Status* and expand the *Firewall Users* widget. Observe the two user sessions:

<!-- page 3476 -->

**6.** View the traffic logs and note the unique session IDs for the websites visited:

<!-- page 3477 -->

**7.** Recall from the SAML server configuration that the `single-logout-URL` of `https://192.0.2.1:7831/remote/saml/logout` was configured. On the client in web browser 2, initiate a SAML single sign out by accessing `https://192.0.2.1:7831/remote/saml/logout`.

**8.** Check that the user information for the first SAML authenticated session for web browser 1 is still present:

```
# diagnose wad user list
ID: 2, VDOM: vdom1, IPv4: 10.1.100.52
  user name
              : samluser
  worker
              : 22
  duration
              : 133
  auth_type
              : Session
  auth_method : SAML
  pol_id
              : 1
  g_id
              : 10
  user_based
              : 0
  expire
              : no
  LAN:
    bytes_in=461676 bytes_out=5421755
  WAN:
    bytes_in=5331434 bytes_out=597899
```

<!-- page 3478 -->
**9.** Go to *Dashboard > Status*, expand the *Firewall Users* widget, and see the first user session corresponding to web browser 1:

**10.** Check the traffic logs and note the unique session ID for the SAML log out request:
