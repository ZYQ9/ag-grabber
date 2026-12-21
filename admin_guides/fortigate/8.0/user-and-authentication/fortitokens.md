---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "User & Authentication"
title: "FortiTokens"
pages: [4074, 4105]
---

# FortiTokens

<!-- page 4074 -->

FortiTokens are security tokens used as part of a multi-factor authentication (MFA) system on FortiGate and FortiAuthenticator. A security token is a 6-digit or 8-digit (configurable) one-time password (OTP) that is used to authenticate one's identity electronically as a prerequisite for accessing network resources. FortiToken is available as either a mobile or a physical (hard) token. Mobile tokens can be purchased as a license, or consumed with points as part of the FortiIdentity Cloud (formerly FortiToken Cloud) service.

FortiToken Mobile and physical FortiTokens store their encryption seeds on the cloud. FortiToken Mobile seeds are generated dynamically when the token is provisioned. They are always encrypted whether in motion or at rest.

You can only register FortiTokens to a single FortiGate or FortiAuthenticator for security purposes. This prevents malicious third parties from making fraudulent requests to hijack your FortiTokens by registering them on another FortiGate or FortiAuthenticator. If re-registering a FortiToken Mobile or Hard Token on another FortiGate is required, you must contact Fortinet Customer Support.

To migrate FortiToken Mobile tokens from FortiAuthenticator to FortiIdentity Cloud, see Migrating FTM tokens from FortiAuthenticator to FortiIdentity Cloud.

Common usage for FortiTokens includes:

- Applying MFA to a VPN dialup user connecting to the corporate network

- Applying MFA to FortiGate administrators

- Applying MFA to firewall authentication and captive portal authentication

The MFA process commonly involves:

- **Something you know**: User password

- **Something you have**: The FortiToken OTP A third factor of authentication is added to the authentication process:

- **Something you are**: Your fingerprint or face To enable the third factor, refer to the Activating FortiToken Mobile on a mobile phone on page 4078 section.

**The following illustrates the FortiToken MFA process:**

**1.** The user attempts to access a network resource. **2.** FortiOS matches the traffic to an authentication security policy and prompts the user for their username and password. **3.** The user enters their username and password. **4.** FortiOS verifies their credentials. If valid, it prompts the user for the FortiToken code. **5.** The user views the current code on their FortiToken. They enter the code at the prompt. **6.** FortiOS verifies the FortiToken code. If valid, it allows the user access to network resources.

<!-- page 4075 -->

**If the FortiToken has drifted, the following must take place for the FortiToken to resynchronize with FortiOS:**

**1.** FortiOS prompts the user to enter a second code to confirm. **2.** The user gets the next code from the FortiToken. They enter the code at the prompt. **3.** FortiOS uses both codes to update its clock to match the FortiToken.

This section includes the following topics to quickly get started with FortiTokens:

- FortiToken Mobile quick start on page 4076

- FortiIdentity Cloud on page 4083

- Registering hard tokens on page 4083

- Managing FortiTokens on page 4086

- FortiToken Mobile Push on page 4088

- Synchronizing LDAP Active Directory users to FortiIdentity Cloud using the two-factor filter on page 4090

- Enable FortiIdentity Cloud seats directly from FortiGate on page 4094

- FortiGuard distribution of updated Apple certificates for push notifications on page 4096

- Configure FTM push with dynamic IP handling in the GUI on page 4097

- Troubleshooting and diagnosis on page 4099

<!-- page 4076 -->

## FortiToken Mobile quick start

FortiToken Mobile is an OATH compliant, event- and time-based one-time password (OTP) generator for mobile devices. It provides an easy and flexible way to deploy and provision FortiTokens to your end users through mobile devices. FortiToken Mobile produces its OTP codes in an application that you can download onto your Android or iOS mobile device without the need for a physical token.

You can download the free FortiToken Mobile application for Android from the Google Play Store, and for iOS from the Apple App Store.

This section focuses on quickly getting started and setting up FortiToken Mobile for use on a FortiGate:

- Registering FortiToken Mobile on page 4076

- Provisioning FortiToken Mobile on page 4077

- Activating FortiToken Mobile on a mobile phone on page 4078

- Applying multi-factor authentication on page 4083

### Registering FortiToken Mobile

To deploy FortiToken Mobile for your end users, you must first register the tokens on your FortiGate. After registering the tokens, you can assign them to your end users.

Each FortiGate comes with two free FortiToken Mobile tokens. These tokens should appear under *User &* *Authentication > FortiTokens*. If no tokens appear, you may import them. Ensure that your FortiGate is registered and has internet access to connect to the FortiToken servers to import the tokens.

**To import FortiTokens from the FortiGate GUI:**

**1.** Go to *User & Authentication > FortiTokens*. **2.** Click the *Import Free Trial Tokens* icon at the top. The two free tokens are imported.

**To import FortiTokens from the FortiGate CLI:**

```
# execute fortitoken-mobile import 0000-0000-0000-0000-0000
# show user fortitoken
```

If only one free token appears, you can first delete that token and then follow the procedure to import the two free tokens from either the GUI or the CLI.

If you have the FortiToken Mobile redemption certificate, you can register FortiToken Mobile on a FortiGate.

**To register FortiToken Mobile from the FortiGate GUI:**

**1.** Go to *User & Authentication > FortiTokens* and click *Create New*. The *New FortiToken* dialog appears. **2.** For the *Type* field, select *Mobile Token*. **3.** Locate the 20-digit code on the redemption certificate and type it in the *Activation Code* field. **4.** Click *OK*. The token is successfully registered.

<!-- page 4077 -->

If you attempt to add invalid FortiToken serial numbers, there is no error message. FortiOS does not add invalid serial numbers to the list.

**To register FortiToken Mobile from the FortiGate CLI:**

```
# execute fortitoken-mobile import <20-digit activation code>
# show user fortitoken
```

FortiToken Mobile stores its encryption seeds on the cloud. You can only register it to a single FortiGate or FortiAuthenticator.

### Provisioning FortiToken Mobile

Once registered, FortiTokens need to be provisioned for users before they can be activated. In this example, you will provision a mobile token for a local user. Similar steps can be taken to assign FortiTokens to other types of users.

**To create a local user and assign a FortiToken in the FortiGate GUI:**

**1.** Go to *User & Authentication > User Definition*, and click *Create New*. The *Users/Groups Creation Wizard* appears. **2.** In the *User Type* tab, select *Local User*, and click *Next*.

**3.** In the *Login Credentials* tab, enter a *Username* and *Password* for the user, and click *Next*.

**4.** In the *Contact Info* tab: **a.** Enable the *Two-factor Authentication* toggle. **b.** Select *FortiToken* for *Authentication Type*.

<!-- page 4078 -->

**c.** Select a *Token* to assign to the user from the drop-down list. **d.** Enter the user's email address in the *Email Address* field. This is the email where the user will receive the QR code for activation of the FortiToken. **e.** Click *Next*.

**5.** In the *Extra Info* tab, make sure the *User Account Status* field is set to Enabled. You can also optionally assign the user to a user group by enabling the *User Group* toggle.

**6.** Click *Submit*. An activation code should be sent to the created user by email or SMS, depending upon the delivery method configured above.

FortiGate has the *Email Service* setting configured using the server *notifications.fortinet.net* by default. To see configuration, go to *System > Settings > General*.

The activation code expires if not activated within the 3-day time period by default. However, the expiry time period is configurable.

**To configure the time period (in hours) for FortiToken Mobile, using the CLI:**

```
config system global
    set two-factor-ftm-expiry <1-168>
end
```

To resend the email or SMS with the activation code, refer to the Managing FortiTokens on page 4086 section.

### Activating FortiToken Mobile on a mobile phone

After your system administrator provisions your token, you receive a notification with an activation code and expiry date via SMS or email. If you do not activate your token by the expiry date, you must contact your system

<!-- page 4079 -->

administrator so that they can reassign your token for activation.

Platforms that support FortiToken Mobile:

| **Platform** | **Device and firmware support** |
|---|---|
| iOS | iPhone, iPad, and iPod Touch with iOS 6.0 and later. |
| Android | Phones and tablets with Android Jellybean 4.1 and later. |
| Windows | Windows 10 (desktop and mobile), Windows Phone 8.1, and Windows Phone 8. FortiToken is a Windows Universal Platform (UWP) application. To download FortiToken for Windows 10 desktop and mobile platforms, see FortiToken for Windows on the Microsoft Store. |

> FortiToken is a Windows Universal Platform (UWP) application. To download FortiToken for Windows 10 desktop and mobile platforms, see FortiToken for Windows on the Microsoft Store.

The following instructions describe procedures when using FortiToken Mobile for iOS on an iPhone. Procedures may vary depending on your device and firmware.

**To activate FortiToken Mobile on iOS:**

**1.** On your iOS device, tap on the FortiToken application icon to open the application. If this is your first time opening the application, it may prompt you to create a PIN for secure access to the application and tokens.

**2.** Tap on the + icon. The *Scan Barcode* screen appears.

<!-- page 4080 -->

**3.** If you received the QR code via email, locate and scan the QR code in your email. **OR** If you received the activation key via SMS, tap on *Enter Manually* at the bottom of the screen, and tap on *Fortinet*. Enter your email address in the *Name* field, the activation key in the *Key* field, and tap *Done*.

**4.** FortiToken Mobile activates your token, and starts generating OTP digits immediately. To view or hide the OTP digits, tap the eye icon.

<!-- page 4081 -->

After you open the application, FortiToken Mobile generates a new 6-digit OTP every 30 seconds. All configured tokens display on the application homescreen.

The FortiToken Mobile activation process described above caters to the MFA process that involves two factors (password and OTP) of the authentication process. A third factor (fingerprint or face) can be enabled as well.

**To enable Touch/Face ID on iOS for FortiToken Mobile:**

**1.** Open the FortiToken application and tap on *Info*.

**2.** Tap on *Touch/Face ID & PIN*.

<!-- page 4082 -->

**3.** Enable and set up a 4-digit *PIN* for the application. The *PIN* is required to be enabled before you can enable *Touch/Face ID*.

**4.** Enable *Touch/Face ID*.

You cannot enable *Touch/Face ID* for FortiToken if *Touch/Face ID* is not set up and enabled for device unlock (*iPhone Unlock* in this case) on iOS. You must first set up and enable *Touch/Face* *ID* from *Settings* on your iOS device.

**5.** When prompted by iOS, allow the FortiToken application to use *Touch/Face ID* by tapping on *OK* in the prompt.

<!-- page 4083 -->

### Applying multi-factor authentication

Multi-factor authentication (MFA) may also be set up for Agentless VPN users, administrators, firewall policy, wireless users, and so on. The following topics explain more about how you may use the newly created user in such scenarios:

- MFA for IPsec VPN: Add FortiToken multi-factor authentication on page 3391

- MFA for Administrators: Administrator account options on page 4168

- MFA with Captive Portal

- MFA for wireless users via Captive Portal

- Configuring FSSO firewall authentication on page 4124

## FortiIdentity Cloud

FortiToken Cloud is now called FortiIdentity Cloud.

FortiIdentity Cloud is an Identity and Access Management as a Service (IDaaS) cloud service offering by Fortinet. It enables FortiGate and FortiAuthenticator customers to add MFA for their respective users, through the use of Mobile tokens or Hard tokens. It protects local and remote administrators as well as firewall and VPN users.

For information, see Getting started—FGT-FIC users in the FortiIdentity Cloud Administration Guide.

## Registering hard tokens

Registering FortiTokens consists of the following steps:

<!-- page 4084 -->

**1.** Adding FortiTokens to FortiOS. **2.** Activating FortiTokens. **3.** Associating FortiTokens with user accounts.

### Adding FortiTokens to FortiOS

You can add FortiTokens to FortiOS in the following ways:

- Add FortiToken serial numbers using the GUI

- Add FortiToken serial numbers using the CLI

- Import FortiTokens using a serial number or seed file using the GUI

**To manually add single hard token to FortiOS using the GUI:**

**1.** Go to *User & Authentication > FortiTokens*. **2.** Click *Create New*. **3.** For *Type*, select *Hard Token*. **4.** In the *Serial Number* field, enter one or more FortiToken serial numbers. **5.** Click *OK*.

**To add multiple FortiTokens to FortiOS using the CLI:**

```
config user fortitoken
    edit <serial_number>
    next
    edit <serial_number2>
    next
end
```

**To import multiple FortiTokens to FortiOS using the GUI:**

**1.** Go to *User & Authentication > FortiTokens*. **2.** Click *Create New*. **3.** For *Type*, select *Hard Token*. **4.** Click *Import*. The *Import Tokens* section slides in on the screen.

<!-- page 4085 -->

**5.** Select *Serial Number File*.

Seed files are only used with FortiToken-200CD. These are special hardware tokens that come with FortiToken seeds on a CD. See the FortiToken Comprehensive Guide for details.

**6.** Click *Upload*. **7.** Browse to the file's location on your local machine, select the file, then click *OK*. **8.** Click *OK*.

### Activating FortiTokens

You must activate the FortiTokens before starting to use them. FortiOS requires connection to FortiGuard servers for FortiToken activation. During activation, FortiOS queries FortiGuard servers about each token's validity. Each token can only be used on a single FortiGate or FortiAuthenticator. If tokens are already registered, they are deemed invalid for re-activation on another device. FortiOS encrypts the serial number and information before sending for added security.

**To activate a FortiToken using the GUI:**

**1.** Go to *User & Authentication > FortiTokens*. **2.** Select the desired FortiTokens that have an *Available* status. **3.** Click *Activate* from the menu above. **4.** Click *Refresh*. The selected FortiTokens are activated.

**To activate a FortiToken using the CLI:**

```
config user fortitoken
    edit <token_serial_num>
        set status activate
    next
end
```

### Associating FortiTokens with user accounts

You can associate FortiTokens with local user or administrator accounts.

**To associate a FortiToken to a local user account using the GUI:**

**1.** Ensure that you have successfully added your FortiToken serial number to FortiOS and that its status is *Available*.

<!-- page 4086 -->

**2.** Go to *User & Authentication > User Definition*. Edit the desired user account. **3.** Enable *Two-factor Authentication*. **4.** From the *Token* dropdown list, select the desired FortiToken serial number. **5.** In the *Email Address* field, enter the user's email address. **6.** Click *OK*.

**To associate a FortiToken to a local user account using the CLI:**

```
config user local
    edit <username>
        set type password
        set passwd "myPassword"
        set two-factor fortitoken
        set fortitoken <serial_number>
        set email-to "username@example.com"
        set status enable
    next
end
```

Before you can use a new FortiToken, you may need to synchronize it due to clock drift.

To associate a FortiToken to an administrator account, refer to the Administrator account options on page 4168 section.

## Managing FortiTokens

This section focuses on the following:

- Resending an activation email on page 4086

- Locking/unlocking FortiTokens on page 4087

- Managing FortiTokens drift on page 4087

- Deactivating FortiTokens on page 4088

- Moving FortiTokens to another device on page 4088

- High availability clustering with FortiToken on page 4088

### Resending an activation email

**To resend an activation email/SMS for a mobile token on a FortiGate:**

**1.** Go to *User & Authentication > User Definition* and edit the user. **2.** Click *Send Activation Code Email* from the *Two-factor Authentication* section.

<!-- page 4087 -->

### Locking/unlocking FortiTokens

**To change FortiToken status to active or to lock:**

```
config user fortitoken
    edit <token_serial_num>
        set status <active | lock>
    next
end
```

A user attempting to log in using a locked FortiToken cannot successfully authenticate.

### Managing FortiTokens drift

**If the FortiToken has drifted, the following must take place for the FortiToken to resynchronize with FortiOS:**

**1.** FortiOS prompts the user to enter a second code to confirm. **2.** The user gets the next code from the FortiToken. They enter the code at the prompt. **3.** FortiOS uses both codes to update its clock to match the FortiToken.

If you still experience clock drift, it may be the result of incorrect time settings on your mobile device. If so, make sure that the mobile device clock is accurate by confirming the network time and the correct timezone.

If the device clock is set correctly, the issue could be the result of the FortiGate and FortiTokens being initialized prior to setting an NTP server. This will result in a time difference that is too large to correct with the synchronize function. To avoid this, selected Tokens can be manually drift adjusted.

**To show current drift and status for each FortiToken:**

```
# diagnose fortitoken info
FORTITOKEN DRIFT STATUS
FTK200XXXXXXXXXC 0 token already activated, and seed won't be returned
FTK200XXXXXXXXXE 0 token already activated, and seed won't be returned
FTKMOBXXXXXXXXXA 0 provisioned
FTKMOBXXXXXXXXX4 0 new
Total activated token: 0
Total global activated token: 0
Token server status: reachable
```

This command lists the serial number and drift for each configured FortiToken. You can check if it is necessary to synchronize the FortiGate and any particular FortiTokens.

**To adjust Mobile FortiToken for drift:**

```
# execute fortitoken sync <FortiToken_ID> <token_code1> <next_token_code2>
```

<!-- page 4088 -->
### Deactivating FortiTokens

**To deactivate FortiToken on a FortiGate:**

**1.** Go to *User & Authentication > User Definition*. **2.** Select and edit the user for which you want to deactivate the token. **3.** Disable the *Two-factor Authentication* toggle. **4.** Click *OK*. The token will be removed from the user's *Two-factor Authentication* column. The user will also be removed from the token's *User* column under *User & Authentication > FortiTokens*.

### Moving FortiTokens to another device

FortiTokens can only be activated on a single FortiGate or FortiAuthenticator. To move FortiTokens to another device, you would first have to reset the registered FortiTokens on a device and then reactivate them on another device.

To reset Hard tokens registered to a FortiGate appliance (non-VM model), you can reset all hardware FTK200 tokens from the Support Portal, or during RMA transfer. See the Migrating users and FortiTokens to another FortiGate KB article, for more information.

The above process will reset all Hard tokens and you cannot select individual tokens to reset.

To reset FortiToken Mobile, a single Hard token, a Hard token registered to a VM, and so on, an administrator must contact Customer Support and/or open a ticket on the Support Portal.

Once reset, the FortiTokens can be activated on another FortiGate or FortiAuthenticator.

### High availability clustering with FortiToken

When setting up an HA cluster with multiple FortiGate or FortiAuthenticator units, you must register and apply any FortiToken Mobile licenses to the primary unit. This can be done before or after configuring the unit for HA operation. After HA is established, all tokens are automatically synchronized across all cluster members. As a result, only a single FortiToken Mobile license is required per HA cluster. FortiTokens cannot be provisioned from an unregistered FortiGate or a secondary units in an HA setup.

## FortiToken Mobile Push

FortiToken Mobile Push allows authentication requests to be sent as push notifications to the end user's FortiToken Mobile application.

The FortiToken Mobile push service operates as follows:

**1.** FortiGate sends a DNS query to the FortiToken Mobile Push proxy server (*push.fortinet.com*). **2.** FortiGate connects to the proxy server via an encrypted connection over TCP/443. **3.** The proxy server handles the notification request by making a TLS connection with either Apple (for iOS) or Google (for Android) notification servers. Notification data may include the recipient, session, FortiGate

<!-- page 4089 -->

callback IP and port, and so on. **4.** The notification service from either Apple or Google notifies the user's mobile device of the push request. **5.** The FortiToken Mobile application on the user's mobile displays a prompt for the user to either *Approve* or *Deny* the request.

**To configure FortiToken Mobile push services using the CLI:**

```
config system ftm-push
    set proxy {enable | disable}
    set interface <string>
    set server-port [1-65535]
    set server-cert <certificate-name>
    set server <ip-address>
    set status enable
end
```

The default server port is `4433`.

The server IP address is the public IP address of the FortiOS interface that FortiToken Mobile calls back to. FortiOS uses this IP address for incoming FortiToken Mobile calls.

If an SSL VPN user authenticates with their token, then logs out and attempts to reauthenticate within a minute, a *Please wait* `x` *seconds to login again* message displays. This replaces a previous error/permission denied message. The `x` value depends on the calculation of how much time is left in the current time step.

<!-- page 4090 -->

```
config system interface
    edit "guest"
        set allowaccess ftm
    next
end
```

FortiOS supports FortiAuthenticator-initiated FortiToken Mobile Push notifications for users attempting to authenticate through an SSL VPN and/or RADIUS server (with FortiAuthenticator as the RADIUS server).

## Synchronizing LDAP Active Directory users to FortiIdentity Cloud using the tw...

To synchronize Active Directory users and apply two-factor authentication using FortiIdentity Cloud (formerly FortiToken Cloud), two-factor authentication can be enabled in the `user ldap` object definition in FortiOS. By default, FortiOS retrieves all Active Directory users in the LDAP server with a valid email or mobile number (`mail` and `mobile` attributes), and synchronizes the users to FortiIdentity Cloud. Users are then created on FortiIdentity Cloud and activation is sent out using email or SMS.

Two-factor filters can be used to reduce the number of the Active Directory users returned, and only synchronize the users who meet the filter criteria.

```
config user ldap
    edit <name>
        set dn <string>
        set two-factor {disable | fortitoken-cloud}
        set two-factor-filter <string>
    next
end
```

| `dn <string>` | Set the distinguished name used to look up entries on the LDAP server. The search for users and groups starts here based on what is defined. |
|---|---|
| `two-factor {disable \|` `fortitoken-cloud}` | Enable/disable two-factor authentication: • `disable`: disable two-factor authentication • `fortitoken-cloud`: use the FortiIdentity Cloud service |
| `two-factor-filter <string>` | Set the filter used to synchronize users to FortiIdentity Cloud. |

<!-- page 4091 -->

When configuring an LDAP connection to an Active Directory server, an administrator must provide Active Directory user credentials.

- To secure this connection, use LDAPS on both the Active Directory server and FortiGate. See Configuring an LDAP server on page 3949 and Configuring client certificate authentication on the LDAP server on page 3964.

- Apply the principle of least privilege. For the LDAP regular bind operation, do not use credentials that provide full administrative access to the Windows server when using credentials. See Configuring least privileges for LDAP admin account authentication in Active Directory on page 3957.

### Two-factor filter examples

In the following examples, a `user ldap` object is defined to connect to an Active Directory on a Windows server. The search will begin in the root of the fortinet-fsso.com directory.

**To configure a default LDAP server configuration without a two-factor filter:**

```
config user ldap
    edit "ad-ldap-auth"
        set server <ip_address>
        set cnid "cn"
        set dn "dc=fortinet-fsso,dc=com"
        set type regular
        set two-factor fortitoken-cloud
        set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"
        set password **********
    next
end
```

When a two-factor filter is not used, all users in the Active Directory with a valid email or mobile number will be retrieved.

### Example 1: specific users and email address with wildcard

With this `two-factor-filter`, users under fortinet-fsso.com that have oliver* in their username and *fortinet* in their email will be matched.

```
config user ldap
    edit "ad-ldap-auth"
        set two-factor-filter "(&(SAMAccountName=oliver*)(mail=*fortinet*))"
    next
end
```

### Example 2: all users with matching email

With this `two-factor-filter`, all users under fortinet-fsso.com with *fortinet* in their email will be matched.

<!-- page 4092 -->

```
config user ldap
    edit "ad-ldap-auth"
        set two-factor-filter "(&(SAMAccountName=*)(mail=*fortinet*))"
    next
end
```

### Example 3: all users in a group

With this `two-factor-filter`, all users within the group fortinet-fsso.com > Testing > ftc-users will be matched.

```
config user ldap
    edit "ad-ldap-auth"
        set two-factor-filter "(&(objectCategory=Person)(sAMAccountName=*)( memberOf=cn=ftc-
users,ou=Testing,dc=fortinet-fsso,DC=com))"
    next
end
```

### Example configuration

In this example, Active Directory users are configured to be synchronized to FortiIdentity Cloud. The same two-factor filter is used from example 1 and searches the Active Directory for users named oliver* with email *fortinet*.

Before configuring the FortiGate:

**1.** Gather the information to connect to the Active Directory server through LDAP. Include all necessary fields, such as the server IP, port, CN name identifier, DN for the start of the search, bind type, and username associated with a regular bind. **2.** Consider the users or groups that require two-factor authentication and should be synchronized. If necessary, group the users under the same group in the Active Directory. **3.** If using a two-factor filter, formulate the `two-factor-filter` string to limit the match. For this example, `(&` `(SAMAccountName=oliver*)(mail=*fortinet*))`. **4.** Test the filter by using the FortiOS CLI to perform a quick LDAP search:

```
# diagnose test authserver ldap-search <server_ip> 389 "ou=Testing,dc=fortinet-fsso,DC=com" cn
Administrator@fortinet-fsso.com PASSWORD 0 '(&(SAMAccountName=oliver*)(mail=*fortinet*))' 2
searching 'ou=Testing,dc=fortinet-fsso,DC=com, cn=cn' on 10.1.100.131:389 for
(Administrator@fortinet-fsso.com, PASSWORD), secure(0), filter((&(SAMAccountName=oliver*)
(mail=*fortinet*))), flag(0x2), page_no(0)...
CN=oliver2022,OU=Testing,DC=Fortinet-FSSO,DC=COM (oliver2022, 0 entries)
```

The user, `oliver2022`, was found. **5.** Estimate how many users will be retrieved, and ensure that the FortiIdentity Cloud account has enough user licenses to support the number of users.

<!-- page 4093 -->

**To configure Active Directory users to be synchronized to FortiIdentity Cloud:**

**1.** Configure the user LDAP settings:

```
config user ldap
    edit "ad-ldap-auth"
        set server "10.1.100.131"
        set cnid "cn"
        set dn "dc=fortinet-fsso,dc=com"
        set type regular
        set two-factor fortitoken-cloud
        set username "cn=Administrator,cn=users,dc=fortinet-fsso,dc=com"
        set password **********
        set two-factor-filter "(&(SAMAccountName=oliver*)(mail=*fortinet*))"
    next
end
```

**2.** In the background, the FortiGate FAS daemon scans the LDAP server for users to be synchronized based on the two-factor filter pattern, but will not send them to the FortiIdentity Cloud server yet. Optionally, verify the users that are retrieved from the Active Directory based on the filter:

```
# diagnose fortitoken-cloud debug enable
# diagnose debug enable
# diagnose fortitoken-cloud sync
...
fas_sync_ftc[2788]: Sending packet to FTC server: "IP-of-FTC-server" Port: 8686(length:444)
fas_sync_ftc[2792]: FTC User Sync Packet(length:444):
POST /api/v1/user_sync HTTP/1.1
Host: ftc.fortinet.com
Connection: keep-alive
User-Agent: FortiGate-401E v7.0.6,build****
Content-Type: application/json
Content-Length: 246
{"users":[{"username":"oliver2022","vdom":"vdom1","email":"o****@fortinet.com","mobile_
number":"XXXXXXXXXXX","user_data":1,"action":"create"}],"sn":"FG4H1E5819900000","cluster_
members":[ "FG4H1E5819900000" ],"group_name":"FGT400D","group_id":"0"}
Reminder: User sync packet not actually sent out because of diagnose purpose!
```

As expected, only the user that matches the current filter is returned. **3.** Manually trigger the synchronization process with FortiIdentity Cloud:

```
# execute fortitoken-cloud sync
```

The user is added to FortiIdentity Cloud, and an activation email or SMS message is sent to the user. **4.** In FortiIdentity Cloud, go to *User Management > Users* to verify that the user was added.

<!-- page 4094 -->

If the activation email was sent, but user has not downloaded and activated the mobile token yet, a pending symbol appears in the *Status* column (such as for the *admin*, *test6*, and *test3* users). **5.** In FortiOS, add the `ad-ldap-auth` object in a user group. The user group can be used for VPN, firewall authentication, and so on.

The `ldap user` object should not be used in remote LDAP user groups that require group matching because it is not supported.

## Enable FortiIdentity Cloud seats directly from FortiGate

Three seats of FortiIdentity Cloud (formerly FortiToken Cloud) are available for FortiGates with FortiCare Premium or FortiCare Elite. A valid support contract must be registered to a FortiCare/FortiCloud account with Fortinet Technical Support. See Product registration with FortiCare on page 122 for more information.

You can access the seats by enabling two-factor authentication within a user or administrator configuration.

The FortiIdentity Cloud seats remains active as long as the support contract is valid.

**To enable the FortiIdentity Cloud seats for a local user:**

**1.** Go to *User & Authentication > User Definition*. **2.** Click *Create new*. **3.** Configure settings as needed. **4.** Enable *Two-factor Authentication*. **5.** Set *Authentication Type* to *FortiToken Cloud*. The *FortiToken Cloud license* field displays *Licensed* and the expiration date of the license. The *Usage* field displays the number of available and used seats. In this example, 0 of 3 (*0/3*) seats are used because the user configuration hasn't been saved yet.

<!-- page 4095 -->

**6.** Complete the remaining fields, and click *OK*. A FortiIdentity Cloud enrollment email is sent to the provided email.

**To enable the FortiIdentity Cloud for an administrator:**

**1.** Go to *System > Administrators*. **2.** Click *Create new > Administrator*. **3.** Enable *Two-factor Authentication*. **4.** Set *Authentication Type* to *FortiToken Cloud*. The *FortiToken Cloud license* field displays *Licensed* and the expiration date of the license. The *Usage* field displays the number of available and used seats. In this example, 1 of 3 (*1/3*) seats are used. After this administrator configuration is saved, a second seat will be used.

<!-- page 4096 -->

**5.** Complete the remaining fields, and click *OK*. A FortiIdentity Cloud enrollment email is sent to the provided email.

**To view the FortiIdentity Cloud status in the CLI:**

```
# execute fortitoken-cloud show
FortiToken Cloud service status: licensed. Region code: 01. Region name: eu.
Service balance: 1.00 users. Expiration date: 2026-07-29. Customer ID: 1336761.
FortiToken Cloud account number of users: 2, max number of users: 3.
```

## FortiGuard distribution of updated Apple certificates for push notifications

Push notifications for iPhone (for the purpose of two-factor authentication) require a TLS server certificate to authenticate to Apple. As this certificate is only valid for one year, a service extension allows FortiGuard to distribute updated TLS server certificates to FortiGate when needed.

FortiGuard update service updates local Apple push notification TLS server certificates when the local certificate is expired. FortiGuard update service also reinstalls certificates when the certificates are lost.

You can verify that the feature is working on the FortiGate by using the CLI shell.

<!-- page 4097 -->

**To verify certificate updates:**

**1.** Using FortiOS CLI shell, verify that all certificates are installed:

```
/data/etc/apns # ls -al
drwxr-xr-x
              2 0
                         0
                                 Tue Jan 15 08:42:39 2019
                                                                  1024 .
drwxr-xr-x
             12 0
                         0
                                 Tue Jan 15 08:45:00 2019
                                                                  2048 ..
-rw-r--r--
              1 0
                         0
                                 Sat Jan 12 00:06:30 2019
                                                                  2377 apn-dev-cert.pem
-rw-r--r--
              1 0
                         0
                                 Sat Jan 12 00:06:30 2019
                                                                  1859 apn-dev-key.pem
-rw-r--r--
              1 0
                         0
                                 Sat Jan 12 00:06:30 2019
                                                                  8964 apn-dis-cert.pem
-rw-r--r--
              1 0
                         0
                                 Sat Jan 12 00:06:30 2019
                                                                  4482 apn-dis-key.pem
```

**2.** Rename all current Apple certificates. Apple push notification no longer works after you rename the certificates.

```
/data/etc/apns # mv apn-dis-cert.pem apn-dis-cert.pem.save
/data/etc/apns # mv apn-dev-key.pem apn-dev-key.pem.save
/data/etc/apns # mv apn-dev-cert.pem apn-dev-cert.pem.save
/data/etc/apns # mv apn-dis-key.pem apn-dis-key.pem.save
/data/etc/apns # ls -al
drwxr-xr-x
             2 0
                  0
                      Tue Jan 15 08:51:15 2019
                                                1024 .
drwxr-xr-x
            12 0
                  0
                      Tue Jan 15 08:45:00 2019
                                                2048 ..
-rw-r--r--
             1 0
                  0
                      Sat Jan 12 00:06:30 2019
                                                2377 apn-dev-cert.pem.save
-rw-r--r--
             1 0
                  0
                      Sat Jan 12 00:06:30 2019
                                                1859 apn-dev-key.pem.save
-rw-r--r--
             1 0
                  0
                      Sat Jan 12 00:06:30 2019
                                                8964 apn-dis-cert.pem.save
-rw-r--r--
             1 0
                  0
                      Sat Jan 12 00:06:30 2019
                                                4482 apn-dis-key.pem.save
```

**3.** Run a FortiGuard update, and verify that all certificates are installed again:

```
/data/etc/apns # ls -al
drwxr-xr-x
             2 0
                  0
                      Tue Jan 15 08:56:20 2019
                                                1024 .
drwxr-xr-x
            12 0
                  0
                      Tue Jan 15 08:56:15 2019
                                                2048 ..
-rw-r--r--
             1 0
                  0
                      Sat Jan 12 00:06:30 2019
                                                2377 apn-dev-cert.pem.save
-rw-r--r--
             1 0
                  0
                      Sat Jan 12 00:06:30 2019
                                                1859 apn-dev-key.pem.save
-rw-r--r--
             1 0
                  0
                      Tue Jan 15 08:56:20 2019
                                                2167 apn-dis-cert.pem
                                                                       <-- downloaded from
FortiGuard
-rw-r--r--
             1 0
                  0
                      Sat Jan 12 00:06:30 2019
                                                8964 apn-dis-cert.pem.save
-rw-r--r--
             1 0
                  0
                      Tue Jan 15 08:56:20 2019
                                                1704 apn-dis-key.pem
                                                                       <-- downloaded from
FortiGuard
-rw-r--r--
             1 0
                  0
                      Sat Jan 12 00:06:30 2019
                                                4482 apn-dis-key.pem.save
-rw-r--r--
             1 0
                  0
                      Tue Jan 15 08:56:20 2019
                                                  41 apn-version.dat
                                                                       <-- downloaded from
FortiGuard
/data/etc/apns #
```

## Configure FTM push with dynamic IP handling in the GUI

A new GUI-based configuration page for FTM push has been added to complement the existing CLI setup. Previously, users had to manually enter the IPv4 address or domain name of the FortiToken Mobile push services server, which required updates when the IP address changed. The new option allows users to select an interface instead. The system will automatically use the current IP address of the selected interface, making it ideal for environments where the WAN IP is dynamically assigned.

<!-- page 4098 -->

**To configure FTM push dynamic IP handling in the GUI:**

**1.** Go to *User & Authentication > FortiTokens* and select the *Local token settings* tab. **2.** Set *Push notifications* to *Enabled*. **3.** By default, *Direct push responses to* in set to *Interface*. The IP address of the selected interface is used. This is useful if your WAN IP is dynamically assigned. **4.** Set *Interface* to a physical interface. **5.** Optionally, change the default listening *Port*. **6.** Click *Apply*. **7.** If FortiToken mobile administrative access is not enabled on the selected interface, a pop-up message will ask to enable it. Click *Enable*.

FortiToken mobile administrative access can also be configured in the interface settings; see Configure administrative access to interfaces on page 243.

When an interface is configured in the GUI, the `server` option is empty in the CLI:

```
config system ftm-push
    set proxy enable
    set interface "port9"
    set server ''
    set server-port 4433
    set server-cert "Fortinet_GUI_Server"
    set status enable
end
```

If the IP/FQDN is configured in the GUI, after upgrading from previous FortiOS version, the `interface` option (`server-ip` in previous versions) will be empty and the `server` options will contain the static IP address or FQDN:

```
config system ftm-push
    set proxy enable
    set interface ''
    set server "172.18.60.184"
    set server-port 4433
    set server-cert "Fortinet_GUI_Server"
    set status enable
end
```

<!-- page 4099 -->
## Troubleshooting and diagnosis

This section contains some common scenarios for FortiTokens troubleshooting and diagnosis:

- FortiToken Statuses on page 4099

- Recovering trial FortiTokens on page 4100

- Recovering lost Administrator FortiTokens on page 4101

- Agentless VPN with multi-factor authentication expiry timers on page 4102

- FortiToken drift on page 4103

### FortiToken Statuses

When troubleshooting FortiToken issues, it is important to understand different FortiToken statuses. FortiToken status may be retrieved either from the CLI or the GUI, with a slightly different naming convention.

Before you begin, verify that the FortiGate has Internet connectivity and is also connected to both the FortiGuard and registration servers:

```
# execute ping fds1.fortinet.com
# execute ping directregistration.fortinet.com
# execute ping globalftm.fortinet.net
```

The `globalftm.fortinet.net` server is the Fortinet Anycast server added in FortiOS 6.4.2.

If there are connectivity issues, retrieving FortiToken statuses or performing FortiToken activation could fail. Therefore, troubleshoot connectivity issues before continuing.

**To retrieve FortiToken statuses:**

- In the CLI:

```
# diagnose fortitoken info
```

- In the GUI: Go to *User & Authentication > FortiTokens*.

Various FortiToken statuses in either the CLI or the GUI may be described as follows:

<!-- page 4100 -->

| **CLI** | **GUI** | **Description** |
|---|---|---|
| `new` | *Available* | Newly added, not pending, not activated, not yet assigned. |
| `active` | *Assigned* | Assigned to a user, hardware token. |
| `provisioning` | *Pending* | Assigned to a user and waiting for activation on the FortiToken Mobile app. |
| `provisioned` | *Assigned* | Assigned to user and activated on the FortiToken Mobile app. |
| `provision` `timeout` |  | Token provided to user but not activated on the FortiToken Mobile app. To fix, the token needs to be re-provisioned and activated in time. |
| `token already` `activated, and` `seed won't be` `returned` | *Error* | Token is locked by FortiGuard FDS. The hardware token was already activated on another device and locked by FDS. |
| `locked` |  | Either manually locked by an Administrator (`set status lock`), or locked automatically, for example, when the token is unassigned and the FortiCare FTM provisioning server was unreachable to process that change. |

### Recovering trial FortiTokens

You can recover trial FortiTokens if deleted from a FortiGate, or if stuck in a state where it is not possible to provision to a user.

When a token is stuck in an unusual state or with errors, delete the FortiTokens from the unit and proceed to recover trial FortiTokens.

**To recover trial tokens via the GUI:**

**1.** Go to *User & Authentication > FortiTokens*. **2.** Click the *Import Free Trial Tokens* button at the top. The two free trial tokens are recovered.

**To recover trial tokens via the CLI:**

```
# execute fortitoken-mobile import 0000-0000-0000-0000-0000
```

- Before attempting to recover the trial tokens, both the tokens should be deleted from the unit first.

- If VDOMs are enabled, trial tokens are in the management VDOM (`root` by default).

<!-- page 4101 -->

**Following error codes might come up in the CLI:**

- If the device is not registered:

```
# execute fortitoken-mobile import 0000-0000-0000-0000-0000
import fortitoken license error: -7571
```

- If the serial number format is incorrect:

```
# execute fortitoken-mobile import 0000-0000-0000-0000-00
import fortitoken license error: -7566
```

### Recovering lost Administrator FortiTokens

If an Administrator loses their FortiToken or the FortiToken is not working, they will not be able to log into the admin console through the GUI or the CLI. If there is another Administrator that can log into the device, they may be able to reset the two-factor settings configured for the first Administrator, or create a new Admin user for them. Note that a *super_admin* user will be able to edit other admin user settings, but a *prof_admin* user will not be able to edit *super_admin* settings.

In the case where there are no other administrators configured, the only option is to flash format the device and reload a backup config file. You must have console access to the device in order to format and flash the device. It is recommended to be physically on site to perform this operation.

Before formatting the device, verify that you have a backup config file. You may or may not have the latest config file backed up, though you should consider using a backed up config file, and reconfigure the rest of the recent changes manually. Otherwise, you may need to configure your device starting from the default factory settings.

**To recover lost Administrator FortiTokens:**

**1.** If you have a backed up config file: **a.** Open the config file and search for the specific admin user. For representational purposes we will use `Test` in our example.

```
# edit "Test"
    set accprofile "super_admin"
    set vdom "root"
    set two-factor fortitoken
    set fortitoken "FTKXXXXXXXXXX"
    set email-to "admin@email.com"
    set password *********
    next
end
```

**b.** Once you find the settings for the `Test` user, delete the `fortitoken`-related settings:

```
# edit "Test"
    set accprofile "super_admin"
    set vdom "root"
    set password *********
    next
end
```

<!-- page 4102 -->
**2.** Format the boot device during a maintenance window and reload the firmware image using instructions in the Formatting and loading FortiGate firmware image using TFTP KB article. **3.** Once the reload is complete, log into the admin console from the GUI using the default admin user credentials, and go to *Configuration > Restore* from the top right corner to reload your config file created in Step 1 above. **4.** Once the FortiGate reboots and your configuration is restored, you can log in with your admin user credentials.

### Agentless VPN with multi-factor authentication expiry timers

When Agentless VPN is configured with multi-factor authentication (MFA), sometimes you may require a longer token expiry time than the default 60 seconds.

**To configure token expiry timers using the CLI:**

```
config system global
    set two-factor-ftk-expiry <number of seconds>
    set two-factor-ftm-expiry <number of seconds>
    set two-factor-sms-expiry <number of seconds>
    set two-factor-fac-expiry <number of seconds>
    set two-factor-email-expiry <number of seconds>
end
```

These timers apply to the tokens themselves and remain valid for as long as configured above. However, Agentless VPN does not necessarily accept tokens for the entire duration they are valid. To ensure SSLVPN accepts the token for longer durations, you need to configure the remote authentication timeout setting accordingly.

**To configure the remote authentication timeout:**

```
config system global
    set remoteauthtimeout <1-300 seconds>
end
```

Agentless VPN waits for a maximum of five minutes for a valid token code to be provided before closing down the connection, even if the token code is valid for longer.

The `remoteauthtimout` setting shows how long Agentless VPN waits not only for a valid token to be provided before closing down the connection, but also for other remote authentication like LDAP, RADIUS, and so on.

<!-- page 4103 -->

### FortiToken drift

FortiToken Mobile and hardware tokens generate one-time passwords (OTPs) using the Time-based One-Time Password (TOTP) algorithm. This algorithm derives each OTP from the current time, which means the token and FortiGate must agree on what time it is. In practice, a token's internal clock can fall slightly out of sync with FortiGate's clock. This discrepancy is called drift.

Drift is measured in time steps (each step is 60 seconds for TOTP). A drift value of 0 means the clocks are perfectly aligned. A drift value of -1 means the token's clock is one step behind FortiGate's clock.

FortiGate tracks and compensates for drift automatically. When a user successfully authenticates, FortiGate records the offset at which the token code matched and stores it as the stored drift for that token. On subsequent logins, FortiGate uses this stored drift as a starting point for its search, so minor clock differences are tolerated without requiring manual intervention.

### How drift compensation works

When a user enters an OTP, FortiGate does not check only the code generated at the current moment. Instead, it searches a window of time steps around the stored drift value to find a match. This window is called the drift range (also referred to as the search window).

The three values involved are distinct:

| **Value** | **Source** | **Meaning** |
|---|---|---|
| Stored drift | `diagnose fortitoken info` | The saved offset FortiGate uses as its search origin |
| Drift range | Parameter passed to `diagnose` `fortitoken test` | How many steps on either side of the stored drift to search |
| Matched drift (output) | `diagnose fortitoken test` output | The actual time step offset where the code matched |

**Example:** If the stored drift is -1 and the drift range is 1, FortiGate searches time steps -2, -1, and 0. If the token's actual clock alignment is at step 0, authentication succeeds and the output reports `drift=0` — the actual offset found, not the stored drift origin.

After a successful login, FortiGate updates the stored drift to reflect the matched offset. This means drift self-corrects over time as users authenticate normally.

### When to troubleshoot drift

You may need to investigate token drift in the following situations:

- **Authentication failures for a specific token** A user's OTP is consistently rejected even though the token is active and provisioned correctly. The token's clock may have drifted far enough that the OTP falls outside the search window FortiGate is using.

- **Intermittent authentication failures** A user can sometimes log in but authentication fails unpredictably. This can indicate that drift is near the edge of the search window, so whether a given code falls within range depends on exactly when the user submits it.

<!-- page 4104 -->

- **Tokens that were inactive for an extended period** Hardware tokens and mobile tokens that were not used for a long time may accumulate clock drift. The stored drift from the last successful login may no longer reflect the current offset.

- **After a FortiGate time or NTP change** If FortiGate's system clock was adjusted or the NTP source changed, the stored drift values for enrolled tokens may no longer be accurate.

### How to troubleshoot drift

### Step 1: Check the current drift status for all tokens

Run the following command to see each token's stored drift value and activation status:

```
# diagnose fortitoken info
```

Example output:

```
FORTITOKEN DRIFT STATUS
                               FTK210440xxxxx1
                                                0
                                                  active
                               FTK210440xxxxx2
                                                0
                                                  active
                               FTK210440xxxxx3 -1
                                                  active
```

The columns are: token serial number, stored drift, and status. A stored drift of 0 is normal. Non-zero values indicate that FortiGate has compensated for clock skew. A large absolute value (for example, -10 or higher) may indicate the token requires resynchronization.

### Step 2: Test a token's current code against a drift range

To verify whether a specific token's OTP can be matched within a given range, use the diagnostic test command. You will need two consecutive OTP codes from the token (the current code and the next code):

```
# diagnose fortitoken test <token_serial> <current_code> <next_code> <drift_range>
```

- `<drift_range>` is the search window. It controls how many steps on either side of the stored drift are checked.

**Example with a drift range of 10:**

```
# diagnose fortitoken test FTK210440xxxxxx 196396 942887 10
                               Diagnosis successful. Tokens matched (drift=0).
```

**Example with a drift range of 0 (exact match only):**

```
# diagnose fortitoken test FTK210440xxxxxx 196396 942887 0
                               Diagnosis failed (token code drifted too much).
```

If the token matches with a large range but not a small one, the token's actual clock offset has moved away from the stored drift. The stored value will self-correct after the next successful authentication.

<!-- page 4105 -->

### Step 3: Manually resynchronize the token if needed

If authentication is failing and self-correction is not occurring (for example, because the drift is too large for any code to match at all), manually synchronize the token. This resets the stored drift to match the token's current clock offset:

```
# execute fortitoken sync <token_serial>
```

After synchronization, verify the updated drift value with `diagnose fortitoken info` and confirm the token works with `diagnose fortitoken test`.

### Key points to remember

- The stored drift shown in `diagnose fortitoken info` is the search origin, not the final matched offset. A stored drift of -1 does not mean authentication will fail — it means FortiGate starts its search from step -1 and expands outward based on the drift range.

- The matched drift shown in `diagnose fortitoken test` output is the actual offset where the code was found, not the stored drift. These two values will differ when a token's clock has moved since the last successful login.

- Drift corrects itself automatically on every successful login. Manual resynchronization is only required when drift is large enough that no OTP can match within the normal search window.
