---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "System"
title: "Authentication"
pages: [112, 117]
---

# Authentication

<!-- page 112 -->

This section covers the following topics:

- RADIUS on page 112

- TACACS on page 114

## RADIUS

The information you need to configure the system to use a RADIUS server includes:

- The RADIUS server’s domain name or IP address

- The RADIUS server’s shared secret key

The default port for RADIUS traffic is 1812. Some RADIUS servers use port 1645. You can configure the FortiSwitch unit to use port 1645:

```
config system global
   set radius-port 1645
end
```

To configure RADIUS authentication with the GUI:

1. Go to System > Authentication > RADIUS and click Add Server.

<!-- page 113 -->

2. Enter the following information.

| Field | Description |
|---|---|
| Name | Enter a name to identify the RADIUS server on the FortiSwitch unit. |
| Field | Description |
| Primary Server Address | Enter the IPv4 address of the RADIUS server. |
| Primary Server Secret | Enter the server secret key, such as radiusSecret. This key can be a maximum of 16 characters long. This value must match the secret on the RADIUS primary server. |
| Secondary Server Address | Optionally enter the IPv4 address of the secondary RADIUS server. |
| Secondary Server Secret | Optionally, enter the secondary server secret key, such as radiusSecret2. This key can be a maximum of 16 characters long. This value must match the secret on the RADIUS secondary server. |
| Authentication Scheme | If you know the RADIUS server uses a specific authentication protocol, select that protocol from the dropdown list. Otherwise, select Use Default Authentication Scheme. The default authentication scheme will usually work. |
| NAS IP/Called Station ID | Enter the IP address to be used as an attribute in RADIUS access requests. The NAS IP address is a RADIUS setting or IP address of the FortiSwitch interface used to talk to the RADIUS server, if not configured. The Called Station ID is the same value as the NAS IP address but in text format. |
| Include in Every User Group | When this option is enabled, this RADIUS server is automatically included in all user groups. This option is useful if all users will be authenticating with the remote RADIUS server. |

<!-- page 114 -->

3. Click Test Connectivity to check if the RADIUS server address is valid. 4. Click Test User Credentials, enter the user name and password for the RADIUS server, and then click Test to check if the user name and password are valid. 5. Click Add.

To configure the FortiSwitch unit for RADIUS authentication, see Port security on page 201.

## TACACS

This section contains information on using Terminal Access Controller Access-Control System (TACACS+) authentication with your FortiSwitch unit.

This section covers the following topics:

- TACACS+ server on page 114

- Administrative accounts on page 115

- User accounts on page 116

- Example configuration on page 117

### TACACS+ server

TACACS+ is a remote authentication protocol that provides access control for routers, network access servers, and other networked computing devices using one or more centralized servers. TACACS+ allows a client to accept a user

<!-- page 115 -->

name and password and send a query to a TACACS+ authentication server. The server host determines whether to accept or deny the request and sends a response back that allows or denies the user access to the network.

TACACS+ offers fully encrypted packet bodies and supports both IP and AppleTalk protocols. TACACS+ uses TCP port 49, which is seen as more reliable than RADIUS’s UDP protocol.

To configure TACACS+ authentication using the GUI:

1. Go to System > Authentication > TACACS and select Add Server.

2. Enter the following information and select Add.

| Field | Description |
|---|---|
| Name | Enter a name to identify the TACACS server on the FortiSwitch unit. |
| Server Address | Enter the domain name (such as fgt.example.com) or the IP address of the TACACS server. |
| Server Key | Enter the server key for the TACACS server. |
| Authentication Type | Select the authentication type to use for the TACACS+ server. Auto tries PAP, MSCHAP, and CHAP (in that order). |

To configure the FortiSwitch unit for TACACS+ authentication, see TACACS on page 114.

### Administrative accounts

Administrative, or admin, accounts allow access to various aspects of the FortiSwitch configuration. The level of access is determined by the admin profile that is assigned to the admin account.

See Admin on page 78 for the steps to create an admin profile.

TACACS+ is a remote authentication protocol that provides access control for routers, network access servers, and other network computing devices using one or more centralized servers. If you have configured TACACS+ support and

<!-- page 116 -->

an administrator is required to authenticate using a TACACS+ server, the FortiSwitch unit contacts the TACACS+ server for authentication.

Using the GUI:

1. Go to System > Admin > Administrators and select Add Administrator. 2. Give the administrator account an appropriate name. 3. Select Remote for the administrator type. 4. Select a user group for remote users. 5. Enable Wildcard. 6. Select an administrator profile. 7. Select Add.

Using the CLI:

```
config system admin
   edit tacuser
      set remote-auth enable
      set wildcard enable
      set remote-group <group>
      set accprofile <profile>
   end
end
```

### User accounts

User accounts identify a network user and determine what parts of the network the user is allowed to access.

To configure a user account:

```
config user tacacs+
   edit <tacserver>
      set authen-type {ascii | auto | chap | ms_chap | pap}
      set authorization enable
      set key <authorization_key>
      set server <server>
   end
end
```

To configure a user group:

```
config user group
   edit <tacgroup>
      set member <tacserver>
      config match
         edit 1
            set server-name <server>
            set group-name <group>
         end
      end
   end
end
```

<!-- page 117 -->
### Example configuration

The following is an example configuration of a TACACS+ user account, with the CLI syntax shown to create it:

1. Configuring a TACACS user account for login authentication:

```
config user tacacs+
   edit tacserver
   set authen-type ascii
   set authorization enable
   set key temporary
   set server tacacs_server
end
```

2. Configuring a TACACS+user group:

```
config user group
   edit tacgroup
      set member tacserver
      config match
         edit 1
            set server-name tacserver
            set group-name tacgroup
         end
      end
   end
end
```

3. Configuring a TACACS+ system admin user account:

```
config system admin
   edit tacuser
      set remote-auth enable
      set wildcard enable
      set remote-group tacgroup
      set accprofile noaccess
   end
end
```
