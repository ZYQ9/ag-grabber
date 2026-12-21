---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "User & Authentication"
title: "FSSO"
pages: [4113, 4131]
---

# FSSO

<!-- page 4113 -->

FortiOS can provide single sign-on capabilities to Windows AD, Citrix, VMware Horizon, Novell eDirectory, Microsoft Exchange, and third-party access point users with the help of FortiAuthenticator or agent software installed on these networks. These entities send information about user logons to the FortiGate unit. With user information such as IP address and user group memberships from the network, FortiGate security policies can allow authenticated network access to users who belong to the appropriate user groups without requesting their credentials again.

Fortinet Single Sign-On (FSSO), through FortiAuthenticator or agents installed on the network, monitors user logons and passes that information to the FortiGate unit. When a user logs on at a workstation in a monitored domain, FSSO:

- Detects the logon event and records the workstation name, domain, and user,

- Resolves the workstation name to an IP address,

- Determines which user groups the user belongs to,

- Sends the user logon information, including IP address and groups list, to the FortiGate unit, and

- Creates one or more log entries on the FortiGate unit for this logon event as appropriate.

When the user tries to access network resources, the FortiGate unit selects the appropriate security policy for the destination. If the user belongs to one of the permitted user groups associated with that policy then the connection is allowed, otherwise the connection is denied.

### FortiAuthenticator

One or more FortiAuthenticator devices can act as the central source for FSSO on the network. They can collect real-time user logon/logoff information from the widest variety of sources, distill that information into FSSO events, and distribute these FSSO events to one or a large number of FortiOS devices. On busy networks, it can

<!-- page 4114 -->

relieve FortiOS devices from the burden of processing the heavy user activity from many network devices into a single authoritative source and supports redundancy options when high availability is required.

FortiAuthenticator can collect user events from:

- SSO Mobility Agent (SSOMA): Standalone agent installed on endpoints reporting real-time user logon/logoff events to the FortiAuthenticator. This is the only FSSO method that allows quick and reliable detection of endpoints going offline.

- FortiClient: Include an SSOMA sub-component that can be enabled for FSSO.

- Third-party network access devices: FortiAuthenticator is able to receive Syslog and/or RADIUS accounting messages from network devices to extract real-time user logon/logoff events.

- Domain Controllers (DC): In a Windows AD network, FortiAuthenticator can optionally obtain logon information by polling the AD domain controllers.

- Domain Controller and Terminal Server agents: Gather information from one or many agents on the network.

- Web-based portals: FortiAuthenticator offer a variety of friendly user portals that can be integrated within a network as a central point of authentication for the network users.

### Agent-based FSSO

Several different FSSO agents can be used in an FSSO implementation:

- Domain Controller (DC) agent

- eDirectory agent

- Citrix/Terminal Server (TS) agent

- Collector Agent

Consult the latest FortiOS Release Notes for operating system compatibility information.

### Domain Controller agent

The Domain Controller (DC) agent must be installed on every domain controller when you use DC Agent mode. The DC agents monitor user logon events and pass the information to the Collector agent, which stores the information and sends it to the FortiGate unit.

### eDirectory agent

The eDirectory agent is installed on a Novell network to monitor user logons and send the required information to the FortiGate unit. It functions much like the Collector agent on a Windows AD domain controller. The agent can obtain information from the Novell eDirectory using either the Novell API or LDAP.

### Terminal Server agent

The Terminal Server (TS) agent can be installed on a Citrix, VMware Horizon 7.4, or Windows Terminal Server to monitor user logons in real time. It functions much like the DC Agent on a Windows AD domain controller.

<!-- page 4115 -->

### Collector agent

The Collector Agent (CA) is installed as a service on a server in the Windows AD network to monitor user logons and send the required information to the FortiGate unit. The Collector agent can collect information from a DC agent (Windows AD) and TS agent (Citrix or VMware Horizon Terminal Server).

In a Windows AD network, the Collector agent can optionally obtain logon information by polling the AD domain controllers. In this case, DC agents are not needed.

The CA is responsible for DNS lookups, group verification, workstation checks, and updating FortiGates on logon records. The FSSO CA sends Domain Local Security Group and Global Security Group information to FortiGate units. The CA communicates with the FortiGate over TCP port 8000 and it listens on UDP port 8002 for updates from the DC agents.

The FortiGate device can have up to five CAs configured for redundancy. If the first CA on the list is unreachable, the next is attempted, and so on down the list until one is contacted.

All DC agents must point to the correct CA port number and IP address on domains with multiple DCs.

A FortiAuthenticator device can act much like a CA, collecting Windows AD user logon information and sending it to the FortiGate device. It is particularly useful in large installations with several FortiGate units. For more information, see the FortiAuthenticator Administration Guide.

### Agentless FSSO

For Windows AD networks, FortiGate devices can also provide SSO capability by directly polling Windows Security Event log entries on Windows DC for user log in information. This configuration does not require a CA or DC agent.

### FortiGate configuration

To configure FSSO on a FortiGate, go to *Security Fabric > External Connectors*.

When creating a new connector, several options for connectors are available under Endpoint/Identity:

- Fortinet single sign-on agent on page 5283 For most FSSO Agent-based deployments, this connector option will be used. Specify either Collector Agent or Local as User Group Source to collect user groups from the Collector Agent, or to match users to user groups from a LDAP server.

- Poll Active Directory server on page 5284 This connection option directly polls Windows Security Event log entries on Windows DC for user log in information.

- RADIUS single sign-on agent on page 5292 FortiGate can authenticate users who have authenticated on a remote RADIUS server by monitoring the RADIUS accounting records forwarded by the RADIUS server to the FortiGate.

- Exchange Server connector on page 5295 FortiGate collects information about authenticated users from corporate Microsoft Exchange Servers.

- Symantec endpoint connector on page 5285

<!-- page 4116 -->

This connector uses client IP information from Symantec Endpoint Protection Manager (SEPM) to assign dynamic IP addresses on FortiOS. Since FSSO is commonly associated with Agent-based FSSO and Agentless FSSO, this chapter will primarily focus on the first two Security Fabric External Connector options.

## FSSO polling connector agent installation

This topic gives an example of configuring a local FSSO agent on the FortiGate. The agent actively polls Windows Security Event log entries on Windows Domain Controller (DC) for user login information. The FSSO user groups can then be used in a firewall policy.

This method does not require any additional software components, and all the configuration can be done on the FortiGate.

**To configure a local FSSO agent on the FortiGate:**

**1.** Configure an LDAP server on the FortiGate on page 4116 **2.** Configure a local FSSO polling connector on page 4116 **3.** Add the FSSO groups to a policy on page 4117

### Configure an LDAP server on the FortiGate

Refer to Configuring an LDAP server on page 3949. The connection must be successful before configuring the FSSO polling connector.

### Configure a local FSSO polling connector

**To configure a local FSSO polling connector:**

**1.** Go to *Security Fabric > External Connectors* and click *Create New*. **2.** In the *Endpoint/Identity* section, select *Poll Active Directory Server*. **3.** Fill in the required information. **4.** For *LDAP Server*, select the server you just created. **5.** Configure the group settings: **a.** For *Users/Groups*, click *Edit*. The structure of the LDAP tree is shown in the *Users/Groups* window. **b.** Click the *Groups* tab. **c.** Select the required groups, right-click on them, and select *Add Selected*. Multiple groups can be selected at one time by holding the CTRL or SHIFT keys. The groups list can be filtered or searched to limit the number of groups that are displayed. **d.** Click the *Selected* tab and verify that the required groups are listed. To remove a group, right-click and select *Remove Selected*. **e.** Click *OK* to save the group settings. **6.** Click *OK* to save the connector settings. **7.** Go back to *Security Fabric > External Connectors*.

<!-- page 4117 -->

**8.** There should be two new connectors:

- The *Local FSSO Agent* is the backend process that is automatically created when the first FSSO polling connector is created.

- The *Active Directory Connector* is the front end connector that can be configured by FortiGate administrators. To verify the configuration, hover the cursor over the top right corner of the connector; a popup window will show the currently selected groups. A successful connection is also shown by a green up arrow in the lower right corner of the connector. If you need to get log in information from multiple DCs, then you must configure other Active Directory connectors for each additional DC to be monitored.

### Add the FSSO groups to a policy

FSSO groups can be used in a policy by either adding them to the policy directly, or by adding them to a local user group and then adding the group to a policy.

**To add the FSSO groups to a local user group:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. **2.** Enter a name for the group in the *Name* field. **3.** Set the *Type* to *Fortinet Single Sign-On (FSSO)*. **4.** In the *Members* field, click the *+* and add the FSSO groups.

**5.** Click *OK*. **6.** Add the local FSSO group to a policy.

**To add the FSSO groups directly to a firewall policy:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** In the *Source* field, click the *+*. In the *Select Entries* pane, select the *User* tab. **3.** Select the FSSO groups. **4.** Configure the remaining settings as required. **5.** Click *OK*.

<!-- page 4118 -->

### Troubleshooting

**If an authenticated AD user cannot access the internet or pass the firewall policy, verify the local FSSO user list:**

```
# diagnose debug authd fsso list
----FSSO logons----
IP: 10.1.100.188 User: test2 Groups: CN=group2,OU=Testing,DC=Fortinet-FSSO,DC=COM Workstation:
MemberOf: CN=group2,OU=Testing,DC=Fortinet-FSSO,DC=COM
Total number of logons listed: 1, filtered: 0
----end of FSSO logons----
```

**1.** Check that the group in *MemberOf* is allowed by the policy. **2.** If the expected AD user is not in list, but other users are, it means that either:

- The FortiGate missed the log in event, which can happen if many users log in at the same time, or

- The user's workstation is unable to connect to the DC, and is currently logged in with cached credentials, so there is no entry in the DC security event log. **3.** If there are no users in the local FSSO user list: **a.** Ensure that the local FSSO agent is working correctly:

```
# diagnose debug enable
# diagnose debug authd fsso server-status
Server Name
                                    Connection Status
                                                        Version
                                                                           Address
-----------
                                    -----------------
                                                        -------
                                                                           -------
FGT_A (vdom1) # Local FSSO Agent
                                    connected
                                                        FSAE server 1.1
                                                                           127.0.0.1
```

The connection status must be `connected`.

**b.** Verify the Active Directory connection status:

```
# diagnose debug fsso-polling detail 1
AD Server Status (connected):
ID=1, name(10.1.100.131),ip=10.1.100.131,source(security),users(0)
port=auto username=Administrator
read log eof=1, latest logon timestamp: Fri Jul 26 10:36:20 2019
polling frequency: every 10 second(s) success(274), fail(0)
LDAP query: success(0), fail(0)
LDAP max group query period(seconds): 0
LDAP status: connected
Group Filter: CN=group2,OU=Testing,DC=Fortinet-
FSSO,DC=com+CN=group21,OU=Testing,DC=Fortinet-FSSO,DC=COM
```

If the polling frequency shows successes and failures, that indicates sporadic network problems or a very busy DC. If it indicates no successes or failures, then incorrect credentials could be the issue. If the LDAP status is connected, then the FortiGate can access the configured LDAP server. This is required for AD group membership lookup of authenticated users because the Windows Security Event log does not include group membership information. The FortiGate sends an LDAP search for group membership of authenticated users to the configure LDAP server.

<!-- page 4119 -->

FortiGate adds authenticated users to the local FSSO user list only if the group membership is one of the groups in `Group Filter`. **4.** If necessary, capture the output of the local FortiGate daemon that polls Windows Security Event logs:

```
# diagnose debug application fssod -1
```

This output contains a lot of detailed information which can be captured to a text file.

### Limitations

- NTLM based authentication is not supported.

- If there are a large number of user log ins at the same time, the FSSO daemon may miss some. Consider using FSSO agent mode if this will be an issue. See Public and private SDN connectors on page 5192 for information.

- The FSSO daemon does not support all of the security log events that are supported by other FSSO scenarios. For example, only Kerberos log in events 4768 and 4769 are supported.

## FSSO using Syslog as source

This example describes how to configure Fortinet Single Sign-On (FSSO) agent on Windows using syslog as the source and a custom syslog matching rule.

The FSSO collector agent must be build 0291 or later, and in advanced mode (see How to switch FSSO operation mode from Standard Mode to Advanced Mode).

**To configure the FSSO agent on Windows:**

**1.** Open the FSSO agent on Windows. **2.** Click *Advanced Settings*. **3.** Go to the *Syslog Source List* tab. **4.** Select *Enable this feature*. **5.** Set *Syslog Listening Port*, or use the default port.

**6.** Click *Manage Rule*. **7.** Create a new syslog rule:

<!-- page 4120 -->

**a.** Click *Add*. **b.** Configure the rule:

| **Trigger** | *722051* |
|---|---|
| **Logon** | *assigned to session* |
| **Username Field** | *User <{{:username}}>* |
| **Client IPv4 Field** | *IPv4 Address <{{:client_ip}}>* |
| **Client IPv6 Field** | *IPv6 Address <{{:client_ipv6}}>* |
| **Group Field** | *Group <{{:group}}>* |
| **Groups List Separator** | *,* |

**c.** To test the rule, enter a sample log line, then click *Test*. **d.** Click *OK*. **8.** Create a new syslog source: **a.** On the *Advanced Settings* window, click *Add*. **b.** Configure the source:

| **Name** | *VPN-Connection* |
|---|---|
| **IP Address** | *192.168.100.12* |
| **Matching Rule** | *VPN* |
| **User Type** | *External*: Users are not defined on the CA and user groups come from the source. *Remote User*: Users are defined on a remote LDAP server and user groups are retrieved from the specified LDAP server. Any group from the syslog messages are ignored. See Connect to a remote LDAP server on page 4121. |

<!-- page 4121 -->

**c.** Click *OK*. **9.** Click *OK*.

### Connect to a remote LDAP server

This section describes how to connect to a remote LDAP server to match the user identity from the syslog server with an LDAP server.

**To connect to a remote LDAP server:**

**1.** Open the FSSO agent on Windows. **2.** Click *Advanced Settings*. **3.** Go to the *Syslog Source List* tab. **4.** Click *Manage LDAP Server*. **5.** Click *Add* and configure the LDAP server settings:

**6.** Click *OK*. **7.** Select the syslog source and click *Edit*.

**8.** Set *User Type* to *Remote User*, and select the LDAP server from the drop-down list.

<!-- page 4122 -->

**9.** Click *OK*.

## Managing collector agent connection failures

Maintaining a stable connection to the collector agent is vital to the operations of FSSO. However, it is also important to plan for failures and mitigate against connection issues.

One option is to configure multiple collector agent servers. The primary server (first server in the configuration) will be preferred. If it is offline, then the second server will be polled and so on down the list of five servers. The FortiGate polls every 10 seconds to check connectivity. If the FortiGate fails over to the next server, there is no automatic fail back mechanism when a preferred server comes back online. You must disconnect the current server for the preferred server to become primary.

Another method to mitigate against connection issues is to configure the `logon-timeout` option. This option is used to manage how long authenticated FSSO users on the FortiGate will remain on the list of authenticated FSSO users when a network connection to the collector agent is lost.

```
config user fsso
    edit <name>
        set server <string>
        set password <string>
        set logon-timeout <integer>
    next
end
```

| **Option** | **Description** |
|---|---|
| `logon-timeout <integer>` | Enter the interval to keep logons after the FSSO server is down, in minutes (1 - 2880, default = 5). |

<!-- page 4123 -->

### Example

In this example, the logon timeout is set for four minutes.

**To configure the FSSO logon timeout:**

**1.** Set the timeout value:

```
config user fsso
    edit "ad"
        set server "10.1.100.141"
        set password ********
        set logon-timeout 4
    next
end
```

**2.** Log on to a PC with a valid FSSO user account. **3.** Enable real-time debugging and check for authd polling collector agent information. During this time, the connection to the collector agent is lost:

```
# diagnose debug enable
# diagnose debug application authd -1
# diagnose debug application fssod -1
021-06-10 16:20:41 authd_timer_run: 2 expired
2021-06-10 16:20:41 authd_epoll_work: timeout 39970
2021-06-10 16:20:46 fsae_io_ctx_process_msg[ad]: received heartbeat 100031
2021-06-10 16:20:46 authd_epoll_work: timeout 1690
2021-06-10 16:20:47 authd_timer_run: 1 expired
2021-06-10 16:20:47 authd_epoll_work: timeout 39990
2021-06-10 16:20:56 fsae_io_ctx_process_msg[ad]: received heartbeat 100032
2021-06-10 16:20:56 authd_epoll_work: timeout 31550
2021-06-10 16:21:00 _event_error[ad]: error occurred in epoll_in: Success
2021-06-10 16:21:00 disconnect_server_only[ad]: disconnecting
2021-06-10 16:21:00 authd_timer_run: 1 expired
2021-06-10 16:21:00 authd_epoll_work: timeout 9620
```

**4.** After about three minutes, check that the FSSO user is still in the list of authenticated users and can connect to the internet:

<!-- page 4124 -->

```
# diagnose firewall auth l
10.1.100.188, TEST1
        type: fsso, id: 0, duration: 229, idled: 229
        server: ad
        packets: in 0 out 0, bytes: in 0 out 0
        user_id: 16777219
        group_id: 3 33554433
        group_name: ad CN=GROUP1,OU=TESTING,DC=FORTINET-FSSO,DC=COM
----- 1 listed, 0 filtered ------
```

**5.** After four minutes, check the debugs again. Note that the FSSO users are cleared:

```
...
2021-06-10 16:24:57 authd_timer_run: 3 expired
2021-06-10 16:24:57 authd_epoll_work: timeout 60000
2021-06-10 16:24:59 [fsae_db_logoff:248]: vfid 0, ip 10.1.100.188, id(0), port_range_sz(0)
2021-06-10 16:24:59 [authd_fp_notify_logoff:444]: vfid 0, ip 10.1.100.188, id 0
2021-06-10 16:24:59 [authd_fp_on_user_logoff:412]: vfid 0, ip 10.1.100.188
2021-06-10 16:24:59 [authd_fp_on_user_logoff:412]: vfid 0, ip 10.1.100.188
2021-06-10 16:24:59 [authd_fp_on_user_logoff:412]: vfid 0, ip 10.1.100.188
2021-06-10 16:24:59 [authd_fpc_on_msg:545]: code 0, type 132, len 28 seq 0
2021-06-10 16:24:59 [authd_fp_on_user_logoff:412]: vfid 0, ip 10.1.100.188
2021-06-10 16:24:59 authd_epoll_work: timeout 21990
# diagnose firewall auth l
----- 0 listed, 0 filtered ------
```

After the connection to the collector agent is restored, all users remain in the list of authenticated users and are synchronized to the FortiGate. The users do not need to log in again for authentication.

## Configuring FSSO firewall authentication

In this example, a Windows network is connected to the FortiGate on port 2, and another LAN, Network_1, is connected on port 3.

All Windows network users authenticate when they log on to their network. Engineering and Sales groups members can access the Internet without reentering their authentication credentials. The example assumes that you have already installed and configured FSSO on the domain controller.

<!-- page 4125 -->

LAN users who belong to the Internet_users group can access the Internet after entering their username and password. The example shows two users: User1, authenticated by a password stored in FortiOS; and User 2, authenticated on an external authentication server. Both users are local users since you create the user accounts in FortiOS.

**1.** Create a locally authenticated user account **2.** Create a RADIUS-authenticated user account **3.** Create an FSSO user group **4.** Create a firewall user group **5.** Define policy addresses **6.** Create security policies

### Creating a locally authenticated user account

User1 is authenticated by a password stored in FortiOS.

**To create a locally authenticated user account in the GUI:**

**1.** Go to *User & Authentication > User Definition* and click *Create New*. **2.** Configure the following settings:

| User Type | Local User |
|---|---|
| User Name | User1 |
| Password | hardtoguess1@@1 |
| User Account Status | Enabled |

**3.** Click *Submit*.

**To create a locally authenticated user account in the CLI:**

```
config user local
    edit user1
        set type password
        set passwd hardtoguess1@@1
    next
end
```

### Creating a RADIUS-authenticated user account

You must first configure FortiOS to access the external authentication server, then create the user account.

**To create a RADIUS-authenticated user account in the GUI:**

**1.** Go to *User & Authentication > RADIUS Servers* and click *Create New*. **2.** Configure the following settings:

<!-- page 4126 -->

| Name | OurRADIUSsrv |
|---|---|
| Authentication method | Default |

> **Primary Server**

| IP/Name | 10.11.101.15 |
|---|---|
| Secret | OurSecret |

**3.** Click *OK*. **4.** Go to *User & Authentication > User Definition* and click *Create New*. **5.** Configure the following settings:

| User Type | Remote RADIUS User |
|---|---|
| User Name | User2 |
| RADIUS Server | OurRADIUSsrv |
| User Account Status | Enabled |

**6.** Click *Submit*.

**To create a RADIUS-authenticated user account in the CLI:**

```
config user radius
    edit OurRADIUSsrv
        set server 10.11.102.15
        set secret OurSecret
        set auth-type auto
    next
end
config user local
    edit User2
        set name User2
        set type radius
        set radius-server OurRADIUSsrv
    next
end
```

### Creating an FSSO user group

This example assumes that you have already set up FSSO on the Windows network and that it used advanced mode, meaning that it uses LDAP to access user group information. You must do the following:

- Configure LDAP access to the Windows AD global catalog

- Specify the collector agent that sends user log in information to FortiOS

- Select Windows user groups to monitor

- Select and add the Engineering and Sales groups to an FSSO user group

<!-- page 4127 -->

**To create an FSSO user group in the GUI:**

**1.** Configure LDAP for FSSO: **a.** Go to *User & Authentication > LDAP Servers* and click *Create New*. **b.** Configure the following settings:

| Name | ADserver |
|---|---|
| Server Name / IP | 10.11.101.160 |
| Distinguished Name | dc=office,dc=example,dc=com |
| Bind Type | Regular |
| Username | cn=FSSO_Admin,cn=users,dc=office,dc=example,dc=com |
| Password | Enter a secure password. |

**c.** Leave other fields as-is. Click *OK*. **2.** Specify the collector agent for FSSO; **a.** Go to *Security Fabric > External Connectors* and click *Create New*. **b.** Under *Endpoint/Identity*, select *FSSO Agent on Windows AD*. **c.** Configure the following settings:

| Name | Enter the Windows AD server name. This name appears in the Windows AD server list when you create user groups. In this example, the name is WinGroups. |
|---|---|
| Server IP/Name | Enter the IP address or name of the server where the agent is installed. The maximum name length is 63 characters. In this example, the IP address is 10.11.101.160. |
| Password | Enter the password of the server where the agent is installed. You only need to enter a password for the collector agent if you configured the agent to require authenticated access. If the TCP port used for FSSO is not the default, 8000, you can run the `config user fsso` command to change the setting in the CLI. |
| Collector Agent AD access mode | Advanced |
| LDAP Server | Select the previously configured LDAP server. In this example, it is ADserver. |
| User/Groups/Organization Units | Select the users, groups, and OUs to monitor. |

**d.** Click *OK*. **3.** Create the FSSO_Internet_users user group: **a.** Go to *User & Authentication > User Groups* and click *Create New*. **b.** Configure the following settings:

| Name | FSSO_Internet_users |
|---|---|

<!-- page 4128 -->

| Type | Fortinet Single Sign-On (FSSO) |
|---|---|
| Members | Engineering, Sales |

**c.** Click *OK*.

**To create an FSSO user group in the CLI:**

```
config user ldap
    edit "ADserver"
        set server "10.11.101.160"
        set dn "cn=users,dc=office,dc=example,dc=com"
        set type regular
        set username "cn=administrator,cn=users,dc=office,dc=example,dc=com"
        set password set_a_secure_password
    next
end
config user fsso
    edit "WinGroups"
        set ldap-server "ADserver"
        set password ********
        set server "10.11.101.160"
    next
end
config user group
    edit FSSO_Internet_users
        set group-type fsso-service
        set member CN=Engineering,cn=users,dc=office,dc=example,dc=com
CN=Sales,cn=users,dc=office,dc=example,dc=com
    next
end
```

### Creating a firewall user group

This example shows a firewall user group with only two users. You can add additional members.

**To create a firewall user group in the GUI:**

**1.** Go to *User & Authentication > User Groups* and click *Create New*. **2.** Configure the following settings:

| Name | Internet_users |
|---|---|
| Type | Firewall |
| Members | User1, User2 |

**3.** Click *OK*.

<!-- page 4129 -->

**To create a firewall user group in the CLI:**

```
config user group
    edit Internet_users
        set group-type firewall
        set member User1 User2
    next
end
```

### Defining policy addresses

**To define policy addresses:**

**1.** Go to *Policy & Objects > Addresses* and select *Address*. **2.** Click *Create New*. **3.** Configure the following settings:

| Name | Internal_net |
|---|---|
| Type | Subnet |
| IP/Netmask | 10.11.102.0/24 |
| Interface | Port 3 |

**4.** Click *OK*. **5.** Create another new address by repeating steps 2-4 using the following settings:

| Name | Windows_net |
|---|---|
| Type | Subnet |
| IP/Netmask | 10.11.101.0/24 |
| Interface | Port 2 |

### Creating security policies

You must create two security policies: one for the firewall group connecting through port 3, and one for the FSSO group connecting through port 2.

**To create security policies using the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. **3.** Configure the following settings:

| Incoming Interface | Port2 |
|---|---|
| Source Address | Windows_net |
| Source User(s) | FSSO_Internet_users |
| Outgoing Interface | Port1 |
| Destination Address | all |
| Schedule | always |
| Service | ALL |
| NAT | Enabled. |
| Security Profiles | You can enable security profiles as desired. |

<!-- page 4130 -->

**4.** Click *OK*. **5.** Create another new policy by repeating steps 2-4 using the following settings:

| Incoming Interface | Port3 |
|---|---|
| Source Address | Internal_net |
| Source User(s) | Internet_users |
| Outgoing Interface | Port1 |
| Destination Address | all |
| Schedule | always |
| Service | ALL |
| NAT | Enabled. |
| Security Profiles | You can enable security profiles as desired. |

**6.** Click *OK*.

**To create security policies using the CLI:**

```
config firewall policy
    edit 0
        set srcintf port2
        set dstintf port1
        set srcaddr Windows_net
        set dstaddr all
        set action accept
        set groups FSSO_Internet_users
        set schedule always
        set service ANY
        set nat enable
    next
    edit 1
        set srcintf port3
        set dstintf port1
        set srcaddr internal_net
        set dstaddr all
        set action accept
        set schedule always
        set groups Internet_users
        set service ANY
        set nat enable
    next
end
```

<!-- page 4131 -->
