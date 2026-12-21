---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "Administrators"
title: "Global administration settings"
pages: [1351, 1364]
---

# Global administration settings

<!-- page 1351 -->

The administration settings page provides options for configuring global settings for administrator access to the FortiManager device. Settings include:

- Ports for HTTPS and HTTP administrative access To improve security, you can change the default port configurations for administrative connections to the FortiManager. When connecting to the FortiManager unit when the port has changed, the port must be included, such as `https://<ip_address>:<port>`. For example, if you are connecting to the FortiManager unit using port 8080, the URL would be `https://192.168.1.99:8080`. When you change to the default port number for HTTP or HTTPS, ensure that the port number is unique.

- Idle timeout settings By default, the GUI disconnects administrative sessions if no activity occurs for five minutes. This prevents someone from using the GUI if the management computer is left unattended.

- GUI language The language the GUI uses. For best results, you should select the language used by the management computer.

- GUI theme The default color theme of the GUI is *Jade*. You can choose another color or an image.

- Password policy Enforce password policies for administrators.

Only super user administrators can access and configure the administration settings. The settings are global and apply to all administrators of the FortiManager unit.

<!-- page 1352 -->

**To configure the administration settings:**

**1.** Go to *System Settings > Settings*.

**2.** Configure the following settings as needed, then click *Apply* to save your changes to all administrator accounts:

> **Administration Settings**

| **HTTP Port** | Enter the TCP port to be used for administrative HTTP access. Default: 80. Select *Redirect to HTTPS* to redirect HTTP traffic to HTTPS. |
|---|---|
| **HTTPS Port** | Enter the TCP port to be used for administrative HTTPS access. Default: 443. |
| **HTTPS** | Select a certificate from the dropdown list. |
| **Idle Timeout** | Enter the number of seconds an administrative connection can be idle before the administrator must log in again, from 60 to 28800 (eight hours). See Idle timeout on page 1358 for more information. |
| **Idle Timeout (API)** | Enter the number of seconds an administrative connection to the API can be idle before the administrator must log in again, from 1 to 28800 (eight hours). Default: 900. |
| **Idle Timeout (GUI)** | Enter the number of seconds an administrative connection to the GUI can be idle before the administrator must log in again, from 60 to 28800 (eight hours). Default: 900. |
| **Access Remote** **GUI via Port** | Enter the port used to remotely connect to managed FortiGate devices. The default port used is 8082. See Remotely access a managed FortiGate on page 275. |

> **View Settings**

<!-- page 1353 -->

| **Language** | Select a language from the dropdown list. See GUI language on page 1358 for more information. |
|---|---|
| **High Contrast** **Theme** | Toggle *ON* to enable a high contrast dark theme in order to make the FortiManager GUI more accessible, and to aid people with visual disability in using the FortiManager GUI. |
| **Other Themes** | Select a theme for the GUI. The selected theme is not applied until you click *Apply*, allowing to you to sample different themes. Default: Jade. |

| **Password Policy** | Click to enable administrator password policies. See Password policy on page 1353 and Password lockout and retry attempts on page 1357 for more information. |
|---|---|

| **Minimum Length** | Select the minimum length for a password, from 8 to 32 characters. Default: 8. |
|---|---|
| **Must Contain** | Select the types of characters a password must contain. |
| **Admin Password** **Expires after** | Select the number of days a password is valid for, after which it must be changed. |
| **Enforce Password** **History** | Enable to set the number of unique new passwords that must be used before an old password can be reused, from 1 to 20. |

| **Fabric Authorization** | Specifies the accessible management IP of FortiManager for FortiOS to retrieve and use for authorization of a Security Fabric connection to FortiManager. When you are using FortiOS to create a Security Fabric connection to FortiManager, a browser pop window is displayed and connects to FortiManager as part of the authorization process. FortiOS retrieves the information specified in FortiManager and provides it to the browser popup window to successfully connect to FortiManager. Without this information, the browser popup window cannot connect to FortiManager in certain topologies, such as when NAT is used. See also Security Fabric authorization information for FortiOS on page 1359. |
|---|---|

| **Authorization** **Address** | Type the accessible management IP for FortiManager. |
|---|---|
| **Authorization** **Port** | If a non-default port is used for the management port of FortiManager, specify the custom port. |

## Password policy

You configure a password policy for local users from *System Settings > Settings*.

When setting up FortiManager 7.6.4 or later, a password policy is enabled and configured by default. However, existing password policy settings are maintained after upgrading. For example, if the password policy is disabled prior to upgrading to FortiManager 7.6.4 or later, it will remain disabled after the upgrade.

<!-- page 1354 -->

When a password policy is enabled, only the current password is remembered for each user in password reuse history.

**To configure the password policy:**

**1.** Go to *System Settings > Settings*. **2.** Enable *Password Policy*. **3.** Configure the following settings, then click *Apply* to apply to password policy.

| **Minimum Length** | Specify the minimum number of characters that a password must be, from 8 to 32. Default: 8. |
|---|---|
| **Must Contain** | Specify the types of characters a password must contain: uppercase and lowercase letters, numbers, and/or special characters. The following settings are selected by default: • *Uppercase Letters* • *Lowercase Letters* • *Numbers (0-9)* • *Special Characters* |
| **Admin Password** **Expires after** | Specify the number of days a password is valid for. When the time expires, an administrator will be prompted to enter a new password. Default: 0. |
| **Enforce Password** **History** | Enable to set the number of unique new passwords that must be used before an old password can be reused, from 1 to 20. Default: disabled. |

## Enhanced administrator password security

The PBKDF2 hashing scheme with randomized salts is now used to store system administrator passwords on the FortiManager to enhance security. Previously the SHA256 hashing algorithm was used.

With this change, a new command is available to maintain FortiManager downgrade:

```
config system password-policy
    set login-lockout-upon-downgrade {enable | disable}
end
```

| `set login-lockout-upon-` `downgrade {enable \|` `disable}` | Enable/disable system administrator login lockout after downgrade to FortiManager firmware that does not support safer passwords (default = disable). When disabled, system administrator passwords with SHA256 hash are kept after successfully converting to PBKDF2 hash. SHA256 hashed passwords are used after downgrading to a firmware version that does not support PBKDF2 hashed passwords. When enabled, system administrator passwords that are converted to PBKDF2 hash will immediately remove the SHA256 hashed password. Upon downgrading the FortiManager firmware to a lower version, where safer passwords are unsupported, the administrators will be locked out. |
|---|---|

<!-- page 1355 -->

When creating a new administrative user in FortiManager 7.6.3 or later, the PBKDF2 hashing scheme is used to store the password. When displayed in the CLI, the password is encoded with a prefix of PB2:

```
# config system admin user
(user)# edit admin2
new entry 'admin2' added
(admin2)# set profileid Super_User
Super user profile selected, adom-access will be set to all
(admin2)# set password 123456
(admin2)# show
config system admin user
    edit "admin2"
        set password ENC
PB2q4Knobgbqda31z0OHOvc19fq5QhvXCuLqXqyaMK3k2iN3zgvyaLAxLKAThYl8U+teWCAeW2rOMYodqCtQi9rOjQkSEdZ1hH
TBMiZAqirRVA=
        set old-password ENC SH2ak0hUxGlkppXtwCaAz0wKZrHiFKTdjOO7XDDSoTQibDNyqfkFYKLLocCHz0=
        set profileid "Super_User"
            config meta-data
                edit "Contact Email"
                next
                edit "Contact Phone"
                next
            end
    next
end
```

### Upgrade

To view system administrator passwords before and after upgrade to FortiManager 7.6.3:

**1.** Before upgrade to FortiManager 7.6.3 or later, view the encoded password. The encoded password shows a SH2 prefix because it was hashed with the SHA256 algorithm:

```
(admin2)# show
config system admin user
    edit "admin2"
        set password ENC SH2ak0hUxGlkppXtwCaAz0wKZrHiFKTdjOO7XDDSoTQibDNyqfkFYKLLocCHz0=
        set profileid "Super_User"
            config meta-data
                edit "Contact Email"
                next
                edit "Contact Phone"
                next
            end
    next
end
```

**2.** Upgrade to FortiManager 7.6.3 or later. Each system administrator password hashed with SHA256 is stored on FortiManager until each system administrator successfully logs in to FortiManager. If a system administrator does not log in to FortiManager after upgrading to 7.6.3 or later, their password remains saved as the SHA256 hashed password.

<!-- page 1356 -->

**3.** Log in to FortiManager. The password is converted to a PBKDF2 hashed password. **4.** View the encoded password. The encoded password shows a PB2 prefix because it was hashed with the PBKDF2 algorithm:

```
FMG-VM64-HV # show system admin user
config system admin user
    ...
    edit "admin2"
        set password ENC
PB2q4Knobgbqda31z0OHOvc19fq5QhvXCuLqXqyaMK3k2iN3zgvyaLAxLKAThYl8U+teWCAeW2rOMYodqCtQi9rOjQkSEd
Z1hHTBMiZAqirRVA=
        set old-password ENC SH2ak0hUxGlkppXtwCaAz0wKZrHiFKTdjOO7XDDSoTQibDNyqfkFYKLLocCHz0=
        set profileid "Super_User"
            set policy-package "all_policy_packages"
            set policy-block "all_policy_blocks"
            config meta-data
                edit "Contact Email"
                next
                edit "Contact Phone"
                next
            end
    next
end
```

### Downgrade

To support downgrading to an older version that does not support the PBKDF2 hashed password, by default, the old SHA256 hashed password is still stored in the system after being converted to PBKDF2. This is controlled by the following setting that is disabled by default:

```
config system password-policy
    set login-lockout-upon-downgrade disable
end
```

The SHA256 hashed password will be removed from the system as soon as it is converted to a PBKDF2 hashed password upon a successful login.

During a downgrade operation, the system will display the following (see bold text below):

```
Downgrade FMG_VM64 image from v7.6.3-b3481-250409(Interim) to v7.4.6-b2588-241218(GA.M)
Configure may be lost in a downgrade.
Warning: downgrade image from maturity Interim to GA.M
Image is GA Certified
You are downgrading to a version that does not support safer passwords.
After downgrade, some administrative user no longer will be able to login with local
authentication.
This operation will replace the current firmware version and reboot the system!
Do you want to continue? (y/n)y
```

<!-- page 1357 -->
Administrators can choose to proceed or abort this downgrade.

Finally, if an administrator wants to restore the SHA256 hashed password for a downgrade, they can do the following:

**1.** Disable the login-lockout-upon-downgrade option. **2.** Log out the current administrator. **3.** For each system administrator, log in to the FortiManager to generate the SHA256 hashed password.

After administrator passwords are converted to PBKDF2 hashed passwords, loading the config file to an older version that does not support safer passwords will lock out the administrators.

## Password lockout and retry attempts

By default, the number password retry attempts is set to three, allowing the administrator a maximum of three attempts at logging in to their account before they are locked out for a set amount of time (by default, 60 seconds).

The number of attempts and the default wait time before the administrator can try to enter a password again can be customized. Both settings can be configured using the CLI.

**To configure the lockout duration:**

**1.** Enter the following CLI commands:

```
config system global
    set admin-lockout-duration <seconds>
end
```

**To configure the number of retry attempts:**

**1.** Enter the following CLI commands:

```
config system global
    set admin-lockout-threshold <failed_attempts>
end
```

### Example

To set the lockout threshold to one attempt and set a five minute duration before the administrator can try to log in again, enter the following CLI commands:

```
config system global
    set admin-lockout-duration 300
    set admin-lockout-threshold 1
end
```

<!-- page 1358 -->
## GUI language

The GUI supports multiple languages, including:

- English

- Simplified Chinese

- Traditional Chinese

- Japanese

- Korean

- Spanish

- French

By default, the GUI language is set to *Auto Detect*, which automatically uses the language used by the management computer. If that language is not supported, the GUI defaults to English. For best results, you should select the language used by the operating system on the management computer.

For more information about language support, see the FortiManager Release Notes.

**To change the GUI language:**

**1.** Go to *System Settings > Settings*. **2.** Under the *View Settings*, in the *Language* field, select a language, or *Auto Detect*, from the dropdown list. **3.** Click *Apply* to apply the language change.

## Idle timeout

To ensure security, the idle timeout period should be short. By default, administrative sessions are disconnected if no activity takes place for 900 seconds (15 minutes). This idle timeout is recommended to prevent anyone from using the GUI on a PC that was logged in to the GUI and then left unattended.

There are multiple idle timeout settings, which allows you to control idle timeout for API, GUI, and SSO sessions individually. The *Idle Timeout* setting controls all other idle timeout, including the idle timeout for SSH and console.

The idle timeout for SSO can only be set in the CLI using the following command:

```
config system admin setting
   set idle_timeout_sso <integer>
end
```

For more information, see the FortiManager CLI Reference in the Fortinet Document Library.

<!-- page 1359 -->

**To change the idle timeout:**

**1.** Go to *System Settings > Settings*. **2.** In the *Idle Timeout* field, enter the idle timeout in seconds (60 - 28800, default = 900). **3.** In the *Idle Timeout (API)* field, enter the idle timeout for API sessions in seconds (1 - 28800, default = 900). **4.** In the *Idle Timeout (GUI)* field, enter the idle timeout in seconds (60 - 28800, default = 900). **5.** Click *Apply*. If you need to set the idle timeout for SSO sessions, you must use the FortiManager CLI.

## Security Fabric authorization information for FortiOS

When using FortiOS to create a Security Fabric connection to FortiManager, the process includes device authorization. The authorization process uses a browser popup window that requires communication to FortiManager. Depending on the topology, communication might fail, unless you specify the accessible management IP address and/or port of FortiManager that the browser popup window in FortiOS can use to connect with FortiManager.

FortiOS retrieves this information from FortiManager and makes it available to the browser popup window used for the authorization process.

**To specify the authorization address and/or port:**

**1.** In FortiManager, go to *System Settings > Settings*. **2.** Under *Fabric Authorization*, set the following options:

| **Authorization Address** | Type the GUI-accessible URL for FortiManager. |
|---|---|
| **Authorization Port** | If a non-default port is used, type the port number used for GUI access to FortiManager. |

**3.** Click *Apply*.

## Control administrative access with a local-in policy

Administrative access to FortiManager can be controlled by a IPv4/IPv6 local-in policy. This feature can only be configured using the FortiManager CLI.

For more information, see the FortiManager CLI Reference Guide on the Fortinet Docs Library.

**To create an IPv4 local-in policy to control administrator access to FortiManager:**

**1.** Access the FortiManager CLI. **2.** Enter the following command to create the IPv4 local-in policy:

```
config system local-in-policy
    edit <policy ID>
    new entry '<Policy ID>' added
```

<!-- page 1360 -->
**3.** Configure additional settings for the local-in policy using the `set` command. For example:

```
set
    action
                   Action performed on traffic matching this policy.
    description
                   Description.
    dport
                   List of Destination port number.
    dst
                   List of Destination IP and mask.
    intf
                   List of Incoming interface name.
    protocol
                   Traffic protocol.
    src
                   List of Source IP and mask.
```

**To create an IPv6 local-in policy to control administrator access to FortiManager:**

**1.** Access the FortiManager CLI. **2.** Enter the following command to create the IPv6 local-in policy:

```
config system local-in-policy6
    edit <policy ID>
    new entry '<Policy ID>' added
```

**3.** Configure additional settings for the local-in policy using the `set` command. For example:

```
set
    action
                   Action performed on traffic matching this policy.
    description
                   Description.
    dport
                   List of Destination port number.
    dst
                   Destination IP and prefix.
    intf
                   List of Incoming interface name.
    protocol
                   Traffic protocol.
    src
                   List of Source IP and prefix.
```

**Multiple entries**

FortiManager local-in policies support multiple entries when configuring ports, addresses, and interfaces. For example:

```
config system local-in-policy
    edit 1
        set description "IP group 123"
        set dport "22" "443" "80" "8080" "514"
        set dst "1.1.1.1/16" "2.2.2.2/24" "3.3.3.3/32"
        set intf "port1" "port2"
        set src "1.1.1.1/16" "2.2.2.2/24"
```

<!-- page 1361 -->
## Using custom session labels to identify sessions in the Event Log

In some forensic or troubleshooting scenarios, it is necessary to retrace the full sequence of actions performed by FortiManager administrators during a login session. FortiManager supports the optional ability to set custom session labels to make session identification easier.

When a custom session label is set, all actions performed by the administrator during that session will be tagged with the session label in the *Event Log*.

The custom session label feature can be enabled using the FortiManager CLI. By default, this feature is disabled.

When enabled, you can set the session label mode as one of the following options:

- **Changeable**: The custom session label can be changed during an active session (default).

- **Unique per-session**: After a custom session label has been set, it cannot be changed until the session is terminated.

When custom session labels are enabled, it is mandatory for an administrator to set a custom session label. Unique session labels are not enforced, which means it is possible to have multiple sessions with the same session label.

**To use custom session labels:**

**1.** Enable custom session labels in the FortiManager CLI:

```
config system admin setting
       set custom-session-label {enable | disable}
       set custom-session-label-mode {changeable | unique-per-session}
end
```

**2.** Log in to the FortiManager GUI. Administrators will see a *Set Custom Session Label* dialog after successfully logging in to FortiManager.

<!-- page 1362 -->

**3.** Enter your login credentials and enter a custom session label, then click *Login*. Custom session labels can be up to 36 characters in length. When there are multiple logins from the same administrator, different custom session labels can be used to distinguish the sessions. **4.** View a list of active sessions by going to *Dashboard* and clicking on the *Current Session List* icon in the *System Information* widget. The custom session labels for active users are displayed.

**5.** Go to *System Settings > Event Logs* and review the *Custom Session Label* column to see the session label associated with each event.

<!-- page 1363 -->

### Change an active custom session label

When `changeable` mode is enabled, administrators can change their custom session label during an active session using one of the following methods.

**To change an active session's label:**

**1.** In the *System Information* widget's *Current Session List* menu, select the administrator and click *Edit* *Custom Session Label*.

**2.** In the toolbar's administrator dropdown menu, click *Custom Session Label*.

<!-- page 1364 -->

After changing the session label, you can see the updated session label in the *Current Session List*.
