---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Administrators"
title: "Multi-factor authentication"
pages: [662, 669]
---

# Multi-factor authentication

<!-- page 662 -->

FortiAnalyzer supports the following two methods for multi-factor authentication:

- FortiAuthenticator

- FortiToken Cloud

## Multi-factor authentication with FortiAuthenticator

To configure two-factor authentication for administrators with FortiAuthenticator you will need the following:

- FortiAnalyzer

- FortiAuthenticator

- FortiToken

<!-- page 663 -->

### Configuring FortiAuthenticator

On the FortiAuthenticator, you must create a local user and a RADIUS client.

Before proceeding, ensure you have configured your FortiAuthenticator, created a NAS entry for your FortiAnalyzer, and created or imported FortiTokens. For more information, see the RADIUS Interoperability Guide and FortiAuthenticator Administration Guide in the Fortinet Document Library.

**To create a local user:**

**1.** Go to *Authentication > User Management > Local Users*. **2.** Click *Create New* in the toolbar. **3.** Configure the following settings:

| **Username** | Enter a user name for the local user. |
|---|---|
| **Password creation** | Select Specify a password from the dropdown list. |
| **Password** | Enter a password. The password must be a minimum of 8 characters. |
| **Password confirmation** | Re-enter the password. The passwords must match. |
| **Allow RADIUS** **authentication** | Enable to allow RADIUS authentication. |
| **Role** | Select the role for the new user. |
| **Enable account expiration** | Optionally, select to enable account expiration. For more information see the *FortiAuthenticator Administration Guide*. |

**4.** Click *OK* to continue to the *Change local user* page.

**5.** Configure the following settings, then click *OK*.

| **Disabled** | Select to disable the local user. |
|---|---|
| **Password-based** **authentication** | Leave this option selected. Select *[Change Password]* to change the password for this local user. |
| **Token-based authentication** | Select to enable token-based authentication. |

| **Deliver token** **code by** | Select to deliver token by FortiToken, email, or SMS. Click *Test Token* to test the token. |
|---|---|

| **Allow RADIUS** **authentication** | Select to allow RADIUS authentication. |
|---|---|
| **Enable account expiration** | Optionally, select to enable account expiration. For more information see the *FortiAuthenticator Administration Guide*. |

> **User Role**

| **Role** |  | Select either *Administrator* or *User*. |
|---|---|---|
|  | **Full Permission** | Select to allow Full Permission, otherwise select the admin profiles to apply to the user. This option is only available when *Role* is *Administrator*. |
|  | **Web service** | Select to allow Web service, which allows the administrator to access the web service via a REST API or by using a client application. This option is only available when *Role* is *Administrator*. |
|  | **Restrict admin** **login from trusted** **management** **subnets only** | Select to restrict admin login from trusted management subnets only, then enter the trusted subnets in the table. This option is only available when *Role* is *Administrator*. |
|  | **Allow LDAP** **Browsing** | Select to allow LDAP browsing. This option is only available when *Role* is *User*. |

<!-- page 664 -->

**Create a RADIUS client:**

**1.** Go to *Authentication > RADIUS Service > Clients*. **2.** Click *Create New* in the toolbar. **3.** Configure the following settings, then click *OK*.

| **Name** | Enter a name for the RADIUS client entry. |
|---|---|
| **Client name/IP** | Enter the IP address or Fully Qualified Domain Name (FQDN) of the FortiAnalyzer. |
| **Secret** | Enter the server secret. This value must match the FortiAnalyzer RADIUS server setting at *System Settings > Remote Authentication Server*. |
| **First profile name** | See the *FortiAuthenticator Administration Guide*. |
| **Description** | Enter an optional description for the RADIUS client entry. |
| **Apply this profile based on** **RADIUS attributes** | Select to apply the profile based on RADIUS attributes. |
| **Authentication method** | Select *Enforce two-factor authentication* from the list of options. |
| **Username input format** | Select specific user name input formats. |
| **Realms** | Configure realms. |
| **Allow MAC-based** **authentication** | Optional configuration. |
| **Check machine** **authentication** | Select to check machine based authentication and apply groups based on the success or failure of the authentication. |
| **Enable captive portal** | Enable various portals. |
| **EAP types** | Optional configuration. |

<!-- page 665 -->

For more information, see the *FortiAuthenticator Administration Guide*, available in the Fortinet Document Library.

### Configuring FortiAnalyzer

On the FortiAnalyzer, you need to configure the RADIUS server and create an administrator that uses the RADIUS server for authentication.

**To configure the RADIUS server:**

**1.** Go to *System Settings > Remote Authentication Server*. **2.** Click *Create New > RADIUS Server* in the toolbar. **3.** Configure the following settings, then click *OK*.

| **Name** | Enter a name to identify the FortiAuthenticator. |
|---|---|
| **Server Name/IP** | Enter the IP address or fully qualified domain name of your FortiAuthenticator. |
| **Port** | Enter the port for FortiAuthenticator traffic. |
| **Server Secret** | Enter the FortiAuthenticator secret. |
| **Secondary Server Name/IP** | Enter the IP address or fully qualified domain name of the secondary FortiAuthenticator, if applicable. |
| **Secondary Server Secret** | Enter the secondary FortiAuthenticator secret, if applicable. |
| **Authentication Type** | Select the authentication type the FortiAuthenticator requires. If you select the default *ANY*, FortiAnalyzer tries all authentication types. **Note**: RADIUS server authentication for local administrator users stored in FortiAuthenticator requires the *PAP* authentication type. |

**To create the administrator:**

**1.** Go to *System Settings > Administrators*. **2.** Click *Create New* from the toolbar. **3.** Configure the settings, selecting the previously added RADIUS server from the *RADIUS Server* dropdown list. See Creating administrators on page 617.

<!-- page 666 -->

**4.** Click *OK* to save the settings.

**To test the configuration:**

**1.** Attempt to log in to the FortiAnalyzer GUI with your new credentials. **2.** Enter your user name and password and click *Login*. **3.** Enter your FortiToken pin code and click *Submit* to log in to the FortiAnalyzer.

## Multi-factor authentication with FortiToken Cloud

FortiAnalyzer supports MFA with FortiToken Cloud.

To use MFA with FortiToken Cloud, you must have an active FortiToken Cloud license registered on the same FortiCloud account as FortiAnalyzer. For more information about how to register your FortiToken license on FortiCloud, see How to register your FTC license and the FortiCloud Asset Management guide.

For information about licenses for FortiToken Cloud, see How to Add Licenses to FortiToken Cloud.

**To configure an administrator to use MFA with FortiToken Cloud:**

**1.** Register FortiToken Cloud and FortiAnalyzer to the same FortiCloud account. **2.** In FortiAnalyzer, go to *System Settings > Admin > Administrators* and click *Create New* or edit an existing administrator. **3.** In the *FortiToken Cloud* field, select the token delivery method from the following options:

| **FortiToken Mobile** | Use the FortiToken Mobile app to get tokens. The following information must be provided: • **Email**: Provide the administrator's email address. The administrator is sent an email to the specified address with a link to activate their token in the FortiToken Mobile app on their mobile device. After FortiToken Mobile app is activated, they will receive their token codes through the app. |
|---|---|
| **Email** | Receive the token by email. The following information must be provided: • **Email**: Provide the administrator's email address. Token codes will be sent to the specified email address. |
| **SMS** | Receive the token by SMS message. The following information must be provided: • **Email**: Provide the administrator's email address. • **Country Dial Code**: Select a country code for the mobile number. • **Mobile Number**: Enter a valid mobile phone number for receiving SMS messages. |

<!-- page 667 -->

**4.** Edit other fields as needed and click *OK* to save the administrator configuration. When the FortiToken Cloud is registered to the same FortiCloud account as FortiAnalyzer and the license permits adding a new user, the administrator is automatically synchronized to FortiToken Cloud with the specified *FortiToken Cloud* MFA method. Otherwise, an error message is displayed. You can view the user in *FortiToken Cloud under User Management > Users*. For more information, see the FortiToken Cloud Administration Guide. **5.** When the administrator logs in, they are prompted to enter the token code from their email, SMS, or FortiToken Mobile app.

<!-- page 668 -->

<!-- page 669 -->
