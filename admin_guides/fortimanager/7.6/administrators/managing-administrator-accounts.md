---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Administrators"
title: "Managing administrator accounts"
pages: [1119, 1131]
---

# Managing administrator accounts

<!-- page 1119 -->

Go to *System Settings > Administrators* to view the list of administrators and manage administrator accounts.

<!-- page 1120 -->

Only administrators with the *Super_User* profile can see the complete administrators list. If you do not have certain viewing permissions, you will not see the administrator list. When ADOMs are enabled, administrators can only access the ADOMs they have permission to access.

The following options are available:

| **Create New** | Create a new administrator. See Creating administrators on page 1121. |
|---|---|
| **Edit** | Edit the selected administrator. See Editing administrators on page 1126. |
| **Clone** | Clone the selected administrator. |
| **Move** | Move the adminstrator to a different sequence in the table. |
| **Delete** | Delete the selected administrator or administrators. See Deleting administrators on page 1127. |
| **Table View/Tile View** | Change the view of the administrator list. Table view shows a list of the administrators in a table format. Tile view shows a separate card for each administrator in a grid pattern. |
| **Column Settings** | Change the displayed columns. |
| **Search** | Search the administrators. |
| **Change Password** | Change the selected administrator's password. This option is only available from the right-click menu. See Editing administrators on page 1126. |

The following columns are available:

| **#** | The sequence number. |
|---|---|
| **Name** | The name the administrator uses to log in. |
| **Type** | The user type, as well as if the administrator uses a wildcard. |
| **Profile** | The profile applied to the administrator. See Administrator profiles on page 1153 If a profile is applied per-ADOM for the administrator, they are listed as *ADOM:profile*. |
| **JSON API Access** | The administrators read/write privileges for JSON API. |
| **ADOMs** | The ADOMs the administrator has access to or is excluded from. |
| **Policy Packages** | The policy packages the administrator can access. |
| **Comments** | Comments about the administrator account. This column is hidden by default. |
| **Trusted IPv4 Hosts** | The IPv4 trusted host(s) associated with the administrator. See Trusted hosts on page 1118. |
| **Trusted IPv6 Hosts** | The IPv6 trusted host(s) associated with the administrator. See Trusted hosts on page 1118. This column is hidden by default. |
| **Contact Email** | The contact email associated with the administrator. This column is hidden by default. |
| **Contact Phone** | The contact phone number associated with the administrator. This column is hidden by default. |
| **FortiAI User** | Indicates if the user has access to use the FortiAI assistant. This feature is only available with a valid FortiAI license. See FortiAI on page 866. |

<!-- page 1121 -->

## Creating administrators

To create a new administrator account, you must be logged in as a super user administrator.

You need the following information to create an account:

- Which authentication method the administrator will use to log in to the FortiManager unit. Local, remote, and Public Key Infrastructure (PKI) authentication methods are supported.

- What administrator profile the account will be assigned, or what system privileges the account requires.

- If ADOMs are enabled, which ADOMs the administrator will require access to.

- If using trusted hosts, the trusted host addresses and network masks.

For remote or PKI authentication, the authentication must be configured before you create the administrator. See Authentication on page 1186 for details.

**To create a new administrator:**

**1.** Go to *System Settings > Administrators*. **2.** In the toolbar, click *Create New > Administrator* to display the *Create New Administrator* pane.

<!-- page 1122 -->

**3.** Configure the following settings, and then click *OK* to create the new administrator.

| **User Name** | Enter the name of the administrator will use to log in. |
|---|---|
| **Avatar** | Apply a custom image to the administrator. Click *Add Photo* to select an image already loaded to the FortiManager, or to load an new image from the management computer. |
|  | If no image is selected, the avatar will use the first letter of the user name. |
| **Comments** | Optionally, enter a description of the administrator, such as their role, location, or the reason for their account. |
| **Admin Type** | Select the type of authentication the administrator will use when logging into the FortiManager unit. One of: *LOCAL*, *RADIUS*, *LDAP*, *TACACS+*, *PKI*, *Group*, or *SSO*. See Authentication on page 1186 for more information. |
| **Server or Group** | Select the RADIUS server, LDAP server, TACACS+ server, or group, as required. The server must be configured prior to creating the new administrator. This option is not available if the *Admin Type* is *LOCAL* or *PKI*. |
| **Match all users on remote** **server** | Select this option to automatically add all users from a LDAP server specified in *Admin>Remote Authentication Server*. All users specified in the *Distinguished Name* field in the LDAP server will be added as FortiManager users with the selected Admin Profile. Select this option when the *Admin Type* is *SSO* to create one SAML SSO wildcard admin user to match all users on the identity provider (IdP) server. This FortiManager must be configured as a service provider (SP), added to the IdP, and have the same user profile and ADOM names as the IdP. If this is done, the user is assigned the same profile and ADOMs when logging in as an SSO user on this SP. See SAML admin authentication on page 1195. If this option is not selected, the *User Name* specified must exactly match the LDAP user specified on the LDAP server. This option is not available if the *Admin Type* is *LOCAL* or *PKI*. |
| **Subject** | Enter a comment for the PKI administrator. This option is only available if the *Admin Type* is *PKI*. |
| **CA** | Select the CA certificate from the dropdown list. This option is only available if the *Admin Type* is *PKI*. |
| **Required two-factor** **authentication** | Select to enable two-factor authentication. This option is only available if the *Admin Type* is *PKI*. |
| **New Password** | Enter the password. This option is not available if *Match all users on remote server* is selected. If the *Admin Type* is *PKI*, this option is only available when *Require two-* *factor authentication* is selected. If the *Admin Type* is *RADIUS*, *LDAP*, or *TACACS+*, the password is only used when the remote server is unreachable. |
| **Confirm Password** | Enter the password again to confirm it. This option is not available if *Match all users on remote server* is selected. |
|  | If the *Admin Type* is *PKI*, this option is only available when *Require two-* *factor authentication* is selected. |
| **Force this administrator to** **change password upon next** **log on.** | Force the administrator to change their password the next time that they log in to the FortiManager. This option is only available if *Password Policy* is enabled in *Admin* *Settings*. See Password policy on page 1203. |
| **FortiToken Cloud** | Enable or disable multi-factor authentication with FortiToken Cloud, then select the token delivery method from the following options: • *FortiToken Mobile*: Use the FortiToken Mobile app to get tokens. The administrator is sent an email with a link to activate their token in the FortiToken Mobile app on their mobile device. • *Email*: Receive the token by email. • *SMS*: Receive the token by SMS message. This option is not available if Admin Type is set to *PKI* or *SSO*. For more information, see Multi-factor authentication with FortiToken Cloud on page 1213. |
| **Administrative Domain** | Choose the ADOMs this administrator will be able to access. • *All ADOMs*: The administrator can access all the ADOMs. • *All ADOMs except specified ones*: The administrator cannot access the selected ADOMs. • *Specify*: The administrator can access the selected ADOMs. Specifying the ADOM shows the *Specify Device Group to Access* check box. Select the *Specify Device Group to Access* check box and select the Device Group this administrator is allowed to access. The newly created administrator will only be able to access the devices within the Device Group and sub-groups. If the *Admin Profile* is *Super_User*, then this setting is *All ADOMs*. This field is available only if ADOMs are enabled. See Administrative Domains (ADOMs) on page 1061. |
| **Admin Profile** | Select an administrator profile from the list. The profile selected determines the administrator’s access to the FortiManager unit’s features. See Administrator profiles on page 1153. If the *Administrative Domain* is *Specify*, you can select *Single* or *Per-* *ADOM*. • *Single* (default): Select one admin profile to apply for all ADOMs the administrator can access. • *Per-ADOM*: Select a admin profile for each ADOM that the administrator can access. The administrator's access to the FortiManager's features will vary by ADOM according to the profiles selected. ADOM scoped admin profiles will only be available in the dropdown when the *Administrative Domain* is *Specify* and the *Admin Profile* is *Single*. |
| **Policy Package** | Choose the policy packages this administrator will have access to. • *All Packages*: The administrator can access all the packages. |
|  | • *Specify*: The administrator can access the selected packages or package folder. If you specify a policy package folder, the administrator can access the policy packages in the selected folder and all sub-folders. This option is only available when the *Admin Profile* is not a *Restricted* *Admin* profile. See Restricted administrators on page 1131. |
| **JSON API Access** | Select the permission for JSON API Access. Select *Read-Write*, *Read*, or None. The default is *None*. |
| **Web Filter Profile** | Select the web filter profiles that the restricted administrator will be able to edit. This option is only available when the *Admin Profile* is set to a *Restricted* *Admin* profile. Security profiles can be configured by going to *Policy &* *Objects > Object Configuration*. See Managing objects and dynamic objects on page 510. |
| **IPS Sensor** | Select the IPS profiles that the restricted administrator will be able to edit. This option is only available when the *Admin Profile* is set to a *Restricted* *Admin* profile. Security profiles can be configured by going to *Policy &* *Objects > Object Configuration*. See Managing objects and dynamic objects on page 510. |
| **Application Sensor** | Select the application control profiles that the restricted administrator will be able to edit. This option is only available when the *Admin Profile* is set to a *Restricted* *Admin* profile. Security profiles can be configured by going to *Policy &* *Objects > Object Configuration*. See Managing objects and dynamic objects on page 510. |
| **Theme Mode** | Select *Use Global Theme* to apply a theme to all administrator accounts. Select *Use Own Theme* to allow administrators to select their own theme. |
| **Trusted Hosts** | Optionally, turn on trusted hosts, then enter their IP addresses and netmasks. Up to ten IPv4 and ten IPv6 hosts can be added. See Trusted hosts on page 1118 for more information. |
| **FortiAI User** | When FortiManager has a valid FortiAI license, you can enable this field to enable access to the FortiAI assistant for this user. |
| **Meta Fields** | Optionally, enter the new administrator's email address and phone number. The email address is also used for workflow session approval notifications, if enabled. See Workflow mode on page 1175. |
| **Advanced Options** | Configure advanced options, see Advanced options below. For more information on advanced options, see the *FortiManager CLI* *Reference*. |

<!-- page 1123 -->

<!-- page 1124 -->

<!-- page 1125 -->

<!-- page 1126 -->

**Advanced options**

| **Option** | **Description** | **Default** |
|---|---|---|
| **change-password** | Enable or Disable changing password. | disable |
| **ext-auth-accprofile-** **override** | Enable or Disable overriding the account profile by administrators configured on a Remote Authentication Server. | disable |
| **ext-auth-adom-** **override** | Enable or Disable overriding the ADOM by administrators configured on a Remote Authentication Server. This will also override the *Admin Profile* configured for each ADOM. | disable |
| **ext-auth-group-match** | Specify the group configured on a Remote Authentication Server. | - |
| **fingerprint** | Specify the user certificate fingerprint based on MD5, SHA-1, or SHA-256 hash function. This option is only available if the *Admin Type* is *PKI*. | - |
| **first-name** | Specify the first name. | - |
| **last-name** | Specify the last name. | - |
| **mobile-number** | Specify the mobile number. | - |
| **pager-number** | Specify the pager number. | - |
| **restrict-access** | Enable or Disable restricted access. | disable |

## Editing administrators

To edit an administrator, you must be logged in as a super user administrator. The administrator's name cannot be edited. An administrator's password can be changed using the right-click menu, if the password is not a wildcard.

**To edit an administrator:**

**1.** Go to *System Settings > Administrators*. **2.** Double-click on an administrator, right-click on an administrator and then select *Edit* from the menu, or select the administrator then click *Edit* in the toolbar. The *Edit Administrator* pane opens. **3.** Edit the settings as required, and then select *OK* to apply the changes.

**To change an administrator's password:**

**1.** Go to *System Settings > Administrators*. **2.** Right-click on an administrator and select *Change Password* from the menu. The *Change Password* dialog box opens. **3.** If you are editing the *admin* administrator's password, enter the old password in the *Old Password* field. **4.** Enter the new password for the administrator in the *New Password* and *Confirm Password* fields. **5.** Select *OK* to change the administrator's password.

<!-- page 1127 -->

The current administrator's password can also be changed from the admin menu in the GUI banner. See GUI overview on page 37 for information.

## Deleting administrators

To delete an administrator or administrators, you must be logged in as a super user administrator.

You cannot delete an administrator that is currently logged in to the device.

The *admin* administrator can only be deleted using the CLI.

**To delete an administrator or administrators:**

**1.** Go to *System Settings > Administrators*. **2.** Select the administrator or administrators you need to delete. **3.** Click *Delete* in the toolbar, or right-click and select *Delete*. **4.** Select *OK* in the confirmation box to delete the administrator or administrators.

**To delete an administrator using the CLI:**

**1.** Open a CLI console and enter the following command:

```
config system admin user
   delete <username>
end
```

## Override administrator attributes from profiles

FortiManager administrator accounts can be configured to use the *RPC Permit (JSON API Access)* and *Trusted* *Hosts* attributes that are defined by an administrator profile.

When an administrator has been configured to use the attributes from the profile, the attributes can no longer be changed by editing the administrator account.

This feature can only be configured from the FortiManager CLI.

For more information, see the FortiManager CLI Reference Guide on the Fortinet Document Library.

<!-- page 1128 -->

**To use RPC Permit and Trusted Host administrator attributes from a profile:**

**1.** Go to *System Settings > Administrators*, and create or edit an admin user. **2.** In *Admin Profile* dropdown, select an administrator profile, and click *OK*. **3.** Configure the settings for the `rpc-permit` and/or `trusthost1` attributes in the admin profile. Enter the following commands in the FortiManager CLI:

```
config system admin profile
   edit <profile name>
      set rpc-permit {none | read | read-write}
      set trusthost1 <ip & netmask>
   end
```

**4.** Configure the admin user to use the `from-profile` option for the `rpc-permit` and/or `trusthost1` attributes. Enter the following commands in the FortiManager CLI:

```
config system admin user
   edit <admin user>
      set rpc-permit from-profile
      set trusthost1 from-profile
end
```

**5.** In the FortiManager GUI, go to *System Settings > Administrators* and view the administrator account. The attributes that were configured to use the `from-profile` setting can no longer be edited and display the settings defined in the administrator profile.

<!-- page 1129 -->

## Creating administrators for the FortiManager API

In order to use the FortiManager JSON API, you must first create an administrator.

The type of administrator required depends on if you will be using a predefined API key or session-based authentication.

- **Predefined API key**: A REST API Admin is used to generate a permanent API key, which means the same user account will always share the same session and you do not need to use the login/logout endpoints. Because of this benefit, predefined API keys are useful for simplifying automation workflows.

- **Session-based authentication**: A regular FortiManager administrator with JSON API access is used with the login operation in order to get a session ID that is used in API requests.

Both types of administrators also require that you assign an *Admin Profile* with the appropriate permissions to complete the desired operations.

<!-- page 1130 -->

For more information on using the FortiManager JSON API, see the Fortinet Developer Network (FNDN).

**To create REST API administrator with a predefined API key:**

**1.** Go to *System Settings > Administrators*. **2.** Click the *Create New* dropdown and choose *REST API Admin*. **3.** Configure the following required information:

| **User Name** | Enter a username. |
|---|---|
| **Admin Profile** | Select an admin profile that provides appropriate permissions required to complete the operations needed using the API. |
| **JSON API Access** | Select *Read* or *Read-Write* access, depending on your need. |
| **PKI Group** | (Optional) Certificate matching is supported as an extra layer of security. Both the client certificate and token must match to be granted access to the API. |
| **CORS Allow Origin** | (Optional) Cross Origin Resource Sharing (CORS) allows third-party web apps to make API requests to the FortiManager using the token. |
| **Trusted Hosts** | At least one trusted host must be configured. This trusted host should align with the IP range where the API requests will originate from. |
| **Automatic Register** | When this setting is enabled, the REST API Admin can be used for auto- registration of FortiGate devices in an ASG, and FortiManager will not enforce the specified *Trusted Hosts* settings. When this setting is disabled, *Trusted Hosts* settings are enforced. |

**4.** Configure any remaining settings as required, such as additional role-based access control settings to restrict the administrator to specific ADOMs, policy packages, or policy blocks. **5.** Click *OK* to create the REST API Admin. An API key is automatically generated for the REST API Admin. The API key is permanent and only shown once. **6.** Copy the API key. The generated API key can be used in the request header using the bearer authentication scheme. **7.** Optionally, you can generate a new API key by editing the REST API Admin and clicking *Regenerate API Key*.

**To create an administrator for session-based authentication:**

**1.** Go to *System Settings > Administrators*. **2.** Click the *Create New* dropdown and choose *Administrator*. **3.** Configure the following required information:

| **User Name** | Enter a username. |
|---|---|
| **New Password/Confirm** **Password** | Enter a password. |
| **Admin Profile** | Select an admin profile that provides appropriate permissions required to complete the operations needed using the API. |
| **JSON API Access** | Select *Read* or *Read-Write* access, depending on your need. |

<!-- page 1131 -->

**4.** Configure any remaining settings as required, such as additional role-based access control settings to restrict the administrator to specific ADOMs, policy packages, or policy blocks. **5.** Click *OK* to create the administrator. The username and password of this administrator will be used for the `login` operation on FortiManager which will generate a session ID which is used in API requests.
