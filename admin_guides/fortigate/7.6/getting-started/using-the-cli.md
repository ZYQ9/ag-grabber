---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Getting started"
title: "Using the CLI"
pages: [74, 89]
---

# Using the CLI

<!-- page 74 -->

The Command Line Interface (CLI) can be used in lieu of the GUI to configure the FortiGate. Some settings are not available in the GUI, and can only be accessed using the CLI.

This section briefly explains basic CLI usage. For information about the CLI config commands, see the FortiOS CLI Reference.

- Connecting to the CLI on page 74

- CLI basics on page 77

- Command syntax on page 83

- Subcommands on page 86

- Permissions on page 89

## Connecting to the CLI

You can connect to the CLI using a direct console connection, SSH, the FortiExplorer Go app, or the CLI console in the GUI.

You can access the CLI outside of the GUI in three ways:

- Console connection: Connect your computer directly to the console port of your FortiGate.

- SSH access: Connect your computer through any network interface attached to one of the network ports on your FortiGate.

- FortiExplorer Go: Connect your device to the FortiExplorer Go app on your device to configure, manage, and monitor your FortiGate. See FortiExplorer Go on page 89 for details.

To open a CLI console, click the *_>* icon in the top right corner of the GUI. The console opens on top of the GUI. It can be minimized and multiple consoles can be opened. On many GUI pages, the CLI console can be opened with that pages specific commands already shown by clicking *Edit in CLI* in the right-side gutter.

To edit policies and objects directly in the CLI, right-click on the element and select *Edit in CLI*.

### Console connection

A direct console connection to the CLI is created by directly connecting your management computer or console to the FortiGate using its DB-9 or RJ-45 console port.

Direct console access to the FortiGate may be required if:

- You are installing the FortiGate for the first time and it is not configured to connect to your network.

- You are restoring the firmware using a boot interrupt. Network access to the CLI will not be available until after the boot process has completed, making direct console access the only option.

To connect to the FortiGate console, you need:

<!-- page 75 -->

- A console cable to connect the console port on the FortiGate to a communications port on the computer. Depending on your device, this is one of:

- null modem cable (DB-9 to DB-9)

- DB-9 to RJ-45 cable (a DB-9-to-USB adapter can be used)

- USB to RJ-45 cable

- A computer with an available communications port

- Terminal emulation software

**To connect to the CLI using a direct console connection:**

**1.** Using the console cable, connect the FortiGate unit’s console port to the serial communications (COM) port on your management computer. **2.** Start a terminal emulation program on the management computer, select the COM port, and use the following settings:

| **Bits per second** | 9600 |
|---|---|
| **Data bits** | 8 |
| **Parity** | None |
| **Stop bits** | 1 |
| **Flow control** | None |

**3.** Press *Enter* on the keyboard to connect to the CLI. **4.** Log in to the CLI using your username and password (default: *admin* and no password). You can now enter CLI commands, including configuring access to the CLI through SSH.

### SSH access

SSH access to the CLI is accomplished by connecting your computer to the FortiGate using one of its network ports. You can either connect directly, using a peer connection between the two, or through any intermediary network.

If you do not want to use an SSH client and you have access to the GUI, you can access the CLI through the network using the CLI console in the GUI.

SSH must be enabled on the network interface that is associated with the physical network port that is used.

If your computer is not connected either directly or through a switch to the FortiGate, you must also configure the FortiGate with a static route to a router that can forward packets from the FortiGate to the computer. This can be done using a local console connection, or in the GUI.

To connect to the FortiGate CLI using SSH, you need:

- A computer with an available serial communications (COM) port and RJ-45 port

- An appropriate console cable

- Terminal emulation software

<!-- page 76 -->

- A network cable

- Prior configuration of the operating mode, network interface, and static route.

**To enable SSH access to the CLI using a local console connection:**

**1.** Using the network cable, connect the FortiGate unit’s port either directly to your computer’s network port, or to a network through which your computer can reach the FortiGate. **2.** Note the number of the physical network port. **3.** Using direct console connection, connect and log into the CLI. **4.** Enter the following command:

```
config system interface
    edit <interface_str>
        append allowaccess ssh
    next
end
```

Where `<interface_str>` is the name of the network interface associated with the physical network port, such as `port1`. **5.** Confirm the configuration using the following command to show the interface’s settings:

```
show system interface <interface_str>
```

For example:

```
show system interface port1
    config system interface
        edit "port1"
            set vdom "root"
            set ip 192.168.1.99 255.255.255.0
            set allowaccess ping https ssh
            set type hard-switch
            set stp enable
            set role lan
            set snmp-index 6
        next
    end
```

### Connecting using SSH

Once the FortiGate is configured to accept SSH connections, use an SSH client on your management computer to connect to the CLI.

The following instructions use PuTTy. The steps may vary in other terminal emulators.

**To connect to the CLI using SSH:**

**1.** On your management computer, start PuTTy. **2.** In the *Host Name (or IP address)* field, enter the IP address of the network interface that you are connected to and that has SSH access enabled. **3.** Set the port number to 22, if it is not set automatically.

<!-- page 77 -->

**4.** Select *SSH* for the *Connection type*. **5.** Click *Open*. The SSH client connect to the FortiGate. The SSH client may display a warning if this is the first time that you are connecting to the FortiGate and its SSH key is not yet recognized by the SSH client, or if you previously connected to the FortiGate using a different IP address or SSH key. This is normal if the management computer is connected directly to the FortiGate with no network hosts in between. **6.** Click *Yes* to accept the FortiGate's SSH key. The CLI displays the log in prompt. **7.** Enter a valid administrator account name, such as `admin`, then press *Enter*. **8.** Enter the administrator account password, then press *Enter*. The CLI console shows the command prompt (FortiGate hostname followed by a `#`). You can now enter CLI commands.

If three incorrect log in or password attempts occur in a row, you will be disconnected. If this occurs, wait for one minute, then reconnect and attempt to log in again.

## CLI basics

Basic features and characteristics of the CLI environment provide support and ease of use for many CLI tasks.

### Help

Press the question mark (?) key to display command help and complete commands.

- Press the question mark (?) key at the command prompt to display a list of the commands available and a description of each command.

- Enter a command followed by a space and press the question mark (?) key to display a list of the options available for that command and a description of each option.

- Enter a command followed by an option and press the question mark (?) key to display a list of additional options available for that command option combination and a description of each option.

- Enter a question mark after entering a portion of a command to see a list of valid complete commands and their descriptions. If there is only one valid command, it will be automatically filled in.

### Shortcuts and key commands

| **Shortcut key** | **Action** |
|---|---|
| **?** | List valid complete or subsequent commands. If multiple commands can complete the command, they are listed with their descriptions. |
| **Tab** | Complete the word with the next available match. Press multiple times to cycle through available matches. |
| **Shortcut key** | **Action** |
| **Up arrow or Ctrl + P** | Recall the previous command. Command memory is limited to the current session. |
| **Down arrow, or Ctrl + N** | Recall the next command. |
| **Left or Right arrow** | Move the cursor left or right within the command line. |
| **Ctrl + A** | Move the cursor to the beginning of the command line. |
| **Ctrl + E** | Move the cursor to the end of the command line. |
| **Ctrl + B** | Move the cursor backwards one word. |
| **Ctrl + F** | Move the cursor forwards one word. |
| **Ctrl + D** | Delete the current character. |
| **Ctrl + C** | Abort current interactive commands, such as when entering multiple lines. If you are not currently within an interactive command such as `config` or `edit`, this closes the CLI connection. |
| **\ then Enter** | Continue typing a command on the next line for a multiline command. For each line that you want to continue, terminate it with a backslash ( \ ). To complete the command, enter a space instead of a backslash, and then press *Enter*. |

<!-- page 78 -->

### Command tree

Enter `tree` to display the CLI command tree. To capture the full output, connect to your device using a terminal emulation program and capture the output to a log file. For some commands, use the `tree` command to view all available variables and subcommands.

### Command abbreviation

You can abbreviate words in the command line to their smallest number of non-ambiguous characters.

For example, the command get system status could be abbreviated to `g sy stat`.

### Adding and removing options from lists

When configuring a list, the `set` command will remove the previous configuration.

For example, if a user group currently includes members A, B, and C, the command `set member D` will remove members A, B, and C. To avoid removing the existing members from the group, the command `set members A B` `C D` must be used.

To avoid this issue, the following commands are available:

| **append** | Add an option to an existing list. |
|---|---|

<!-- page 79 -->

|  | For example, `append member D` adds user D to the user group without removing any of the existing members. |
|---|---|
| **select** | Clear all of the options except for those specified. For example, `select member B` removes all member from the group except for member B. |
| **unselect** | Remove an option from an existing list. For example, `unselect member C` removes only member C from the group, without affecting the other members. |

### Environment variables

The following environment variables are support by the CLI. Variable names are case-sensitive.

| **$USERFROM** | The management access type (`ssh`, `jsconsole`, and so on) and the IPv4 address of the administrator that configured the item. |
|---|---|
| **$USERNAME** | The account name of the administrator that configured the item. |
| **$SerialNum** | The serial number of the FortiGate. |

For example, to set a FortiGate device's host name to its serial number, use the following CLI command:

```
config system global
    set hostname $SerialNum
end
```

### Special characters

The following characters cannot be used in most CLI commands: `<`, `>`, `(`, `)`, `#`, `'`, and `"`

If one of those characters, or a space, needs to be entered as part of a string, it can be entered by using a special command, enclosing the entire string in quotes, or preceding it with an escape character (backslash, \).

To enter a question mark (`?`) or a tab, *Ctrl + V* or *Ctrl + Shift + -* (depending on the method being used to access the CLI) must be entered first.

Question marks and tabs cannot be copied into the CLI Console or some SSH clients. They must be typed in.

| **Character** | **Keys** |
|---|---|
| ? | Ctrl + V or Ctrl + Shift + - then ? |
| Tab | Ctrl + V then Tab |
| Space | Enclose the string in single or double quotation marks: `"Security Administrator"` or `'Security Administrator'`. |
| **Character** | **Keys** |
| (as part of a string value, not to end the string) | Precede the space with a backslash: `Security\ Administrator`. |
| ' (as part of a string value, not to begin or end the string) | \' |
| " (as part of a string value, not to begin or end the string) | \" |
| \ | \\ |

<!-- page 80 -->

### Using grep to filter command output

The `get`, `show`, and `diagnose` commands can produce large amounts of output. The `grep` command can be used to filter the output so that it only shows the required information.

The grep command is based on the standard UNIX grep, used for searching text output based on regular expressions.

For example, the following command displays the MAC address of the internal interface:

```
get hardware nic internal | grep Current_HWaddr
    Current_HWaddr
                          00:09:0f:cb:c2:75
```

The following command will display all TCP sessions that are in the session list, including the session list line number in the output:

```
get system session list | grep -n tcp
```

The following command will display all of the lines in the HTTP replacement message that contain `URL` or `url`:

```
show system replacemsg http | grep -i url
```

The following options can also be used:

```
-A <num> After
-B <num> Before
-C <num> Context
```

The `-f` option is available to support contextual output, in order to show the complete configuration. The following example shows the difference in the output when `-f` is used versus when it is not used:

Without `-f`: With `-f`:

```
show | grep ldap-group1
                                                  show | grep -f ldap-group1
    edit "ldap-group1"
        set groups "ldap-group1"
                                                      config user group
                                                          edit "ldap-group1"
                                                              set member "pc40-LDAP"
                                                          next
                                                      end
                                                      config firewall policy
                                                          edit 2
                                                              set srcintf "port31"
                                                              set dstintf "port32"
                                                              set srcaddr "all"
                                                              set action accept
                                                              set identity-based enable
                                                              set nat enable
                                                              config identity-based-policy
                                                                 edit 1
                                                                     set schedule "always"
                                                                     set groups "ldap-group1"
                                                                     set dstaddr "all"
                                                                     set service "ALL"
                                                                 next
                                                              end
                                                          next
                                                      end
```

<!-- page 81 -->
### Language support and regular expressions

Characters such as ñ and é, symbols, and ideographs are sometimes acceptable input. Support varies depending on the type of item that is being configured. CLI commands, objects, field names, and options must use their exact ASCII characters, but some items with arbitrary names or values can be input using your language of choice. To use other languages in those cases, the correct encoding must be used.

Input is stored using Unicode UTF-8 encoding, but is not normalized from other encodings into UTF-8 before it is stored. If your input method encodes some characters differently than in UTF-8, configured items may not display or operate as expected.

Regular expressions are especially impacted. Matching uses the UTF-8 character values. If you enter a regular expression using a different encoding, or if an HTTP client sends a request in a different encoding, matches may not be what is expected.

For example, with Shift-JIS, backslashes could be inadvertently interpreted as the symbol for the Japanese yen ( ¥ ), and vice versa. A regular expression intended to match HTTP requests containing monetary values with a yen symbol may not work it if the symbol is entered using the wrong encoding.

For best results:

- use UTF-8 encoding, or

- use only characters whose numerically encoded values are the same in UTF-8, such as the US-ASCII characters that are encoded using the same values in ISO 8859-1, Windows code page 1252, Shift-JIS, and other encoding methods, or

- for regular expressions that must match HTTP requests, use the same encoding as your HTTP clients.

<!-- page 82 -->

HTTP clients may send requests in encodings other than UTF-8. Encodings usually vary based on the client’s operating system or input language. If the client's encoding method cannot be predicted, you might only be able to match the parts of the request that are in English, as the values for English characters tend to be encoded identically, regardless of the encoding method.

If the FortiGate is configured to use an encoding method other than UTF-8, the management computer's language may need to be changed, including the web browse and terminal emulator. If the FortiGate is configured using non-ASCII characters, all the systems that interact with the FortiGate must also support the same encoding method. If possible, the same encoding method should be used throughout the configuration to avoid needing to change the language settings on the management computer.

The GUI and CLI client normally interpret output as encoded using UTF-8. If they do not, configured items may not display correctly. Exceptions include items such as regular expression that may be configured using other encodings to match the encoding of HTTP requests that the FortiGate receives.

**To enter non-ASCII characters in a terminal emulator:**

**1.** On the management computer, start the terminal client. **2.** Configure the client to send and receive characters using UTF-8 encoding. Support for sending and receiving international characters varies by terminal client. **3.** Log in to the FortiGate. **4.** At the command prompt, type your command and press *Enter*. Words that use encoded characters may need to be enclosed in single quotes ( ' ). Depending on your terminal client’s language support, you may need to interpret the characters into character codes before pressing *Enter*. For example, you might need to enter: `edit` `'\743\601\613\743\601\652'` **5.** The CLI displays the command and its output.

### Screen paging

By default, the CLI will pause after displaying each page worth of text when a command has multiple pages of output. this can be useful when viewing lengthy outputs that might exceed the buffer of terminal emulator.

When the display pauses and shows `--More--`, you can:

- Press *Enter* to show the next line,

- Press *Q* to stop showing results and return to the command prompt,

- Press an arrow key, *Insert*, *Home*, *Delete*, *End*, *Page Up*, or *Page Down* to show the next few pages,

- Press any other key to show the next page, or

- Wait for about 30 seconds for the console to truncate the output and return to the command prompt.

When pausing the screen is disabled, press *Ctrl + C* to stop the output and log out of the FortiGate.

**To disable pausing the CLI output:**

```
config system console
    set output standard
end
```

<!-- page 83 -->
**To enable pausing the CLI output:**

```
config system console
    set output more
end
```

### Editing the configuration file

The FortiGate configuration file can be edited on an external host by backing up the configuration, editing the configuration file, and then restoring the configuration to the FortiGate.

Editing the configuration file can save time is many changes need to be made, particularly if the plain text editor that you are using provides features such as batch changes.

**To edit the configuration file:**

**1.** Backup the configuration. See Configuration backups and reset on page 4129 for details. **2.** Open the configuration file in a plain text editor that supports UNIX-style line endings. **3.** Edit the file as needed.

Do not edit the first line of the configuration file. This line contains information about the firmware version and FortiGate model. If you change the model number, the FortiGate will reject the configuration when you attempt to restore it.

**4.** Restore the modified configuration to the FortiGate. See Configuration backups and reset on page 4129 for details. The FortiGate downloads the configuration file and checks that the model information is correct. If it is correct, the configuration file is loaded and each line is checked for errors. If a command is invalid, that command is ignored. If the configuration file is valid, the FortiGate restarts and loads the downloaded configuration.

## Command syntax

When entering a command, the CLI console requires that you use valid syntax and conform to expected input constraints. It rejects invalid commands. Indentation is used to indicate the levels of nested commands.

Each command line consists of a command word, usually followed by configuration data or a specific item that the command uses or affects.

<!-- page 84 -->

### Notation

Brackets, vertical bars, and spaces are used to denote valid syntax. Constraint notations, such as `<address_` `ipv4>`, indicate which data types or string patterns are acceptable value input.

All syntax uses the following conventions:

| **Angle brackets < >** | Indicate a variable of the specified data type. |
|---|---|
| **Curly brackets { }** | Indicate that a variable or variables are mandatory. |
| **Square brackets [** **]** | Indicate that the variable or variables are optional. For example: `show system interface [<name_str>]` To show the settings for all interfaces, you can enter `show system interface` To show the settings for the Port1 interface, you can enter `show system interface` `port1`. |
| **Vertical bar \|** | A vertical bar separates alternative, mutually exclusive options. For example: `set protocol {ftp \| sftp}` You can enter either `set protocol ftp` or `set protocol sftp`. |
| **Space** | A space separates non-mutually exclusive options. For example: `set allowaccess {ping https ssh snmp http fgfm radius-acct probe-response` `capwap ftm}` You can enter any of the following: `set allowaccess ping` `set allowaccess https ping ssh` `set allowaccess http https snmp ssh ping` In most cases, to make changes to lists that contain options separated by spaces, you need to retype the entire list, including all the options that you want to apply and excluding all the options that you want to remove. |

### Optional values and ranges

Any ﬁeld that is optional will use square-brackets. The overall config command will still be valid whether or not the option is configured.

Square-brackets can be used is to show that multiple options can be set, even intermixed with ranges. The following example shows a ﬁeld that can be set to either a speciﬁc value or range, or multiple instances:

```
config firewall service custom
    set iprange <range1> [<range2> <range3> ...]
end
```

<!-- page 85 -->
### next

The `next` command is used to maintain a hierarchy and flow to CLI commands. It is at the same indentation level as the preceding `edit` command, to mark where a table entry finishes.

The following example shows the next command used in the subcommand `entries`:

After configuring table entry `<2>` then entering `next`, the `<2>` table entry is saved and the console returns to the `entries` prompt:

You can now create more table entries as needed, or enter `end` to save the table and return to the `filepattern` table element prompt.

### end

The `end` command is used to maintain a hierarchy and flow to CLI commands.

The following example shows the same command and subcommand as the `next` command example, except `end` has been entered instead of `next` after the subcommand:

Entering `end` will save the `<2>` table entry and the table, and exit the `entries` subcommand entirely. The console returns to the filepattern table element prompt:

<!-- page 86 -->

## Subcommands

Subcommands are available from within the scope of some commands. When you enter a subcommand level, the command prompt changes to indicate the name of the current command scope. For example, after entering:

```
config system admin
```

the command prompt becomes:

```
(admin)#
```

Applicable subcommands are available until you exit the command, or descend an additional level into another subcommand. Subcommand scope is indicated by indentation.

For example, the `edit` subcommand is only available in commands that affects tables, and the `next` subcommand is available only in the `edit` subcommand:

```
config system interface
    edit port1
        set status up
    next
end
```

The available subcommands vary by command. From a command prompt under the `config` command, subcommands that affect tables and fields could be available.

### Table subcommands

| **edit <table_row>** | Create or edit a table value. In objects such as security policies, `<table_row>` is a sequence number. To create a new table entry without accidentally editing an existing entry, enter `edit 0`. The CLI will confirm that creation of entry 0, but will assign the next unused number when the entry is saved after entering `end` or `next`. For example, to create a new firewall policy, enter the following commands: `config firewall policy` `edit 0` `...` `next` `end` To edit an existing policy, enter the following commands: `config firewall policy` `edit 27` |
|---|---|

<!-- page 87 -->

|  | `...` `next` `end` The `edit` subcommand changes the command prompt to the name of the table value that is being edited, such as `(27) #`. |
|---|---|
| **delete <table_row>** | Delete a table value. For example, to delete firewall policy 27, enter the following commands: `config firewall policy` `delete 27` `end` |
| **purge** | Clear all table values. The `purge` command cannot be undone. To restore purged table values, the configuration must be restored from a backup. |
| **move** | Move an ordered table value. In the firewall policy table, this is equivalent to dragging a policy into a new position. It does not change the policy's ID number. For example, to move policy 27 to policy 30, enter the following commands: `config firewall policy` `move 27 to 30` `end` The `move` subcommand is only available in tables where the order of the table entries matters. |
| **clone <table_row> to <table_** **row>** | Make a clone of a table entry. For example, to create firewall policy 30 as a clone of policy 27, enter the following commands: `config firewall policy` `clone 27 to 30` `end` The `clone` subcommand may not be available for all tables. |
| **rename <table_row> to** **<table_row>** | Rename a table entry. For example to rename an administrator from Fry to Leela, enter the following commands: `config system admin` `rename Fry to Leela` `end` The `rename` subcommand is only available in tables where the entries can be renamed. |
| **get** | List the current table entries. For example, to view the existing firewall policy table entries, enter the following commands: `config firewall policy` `get` |
| **show** | Show the configuration. Only table entries that are not set to default values are shown. |
| **end** | Save the configuration and exit the current `config` command. |

<!-- page 88 -->

Purging the `system interface` or `system admin` tables does not reset default table values. This can result in being unable to connect to or log in to the FortiGate, requiring the FortiGate to be formatted and restored.

### Field subcommands

| **set <field> <value>** | Modify the value of a field. For example, the command `set fsso enable` sets the `fsso` field to the value `enable`. |
|---|---|
| **unset** | Set the field to its default value. |
| **select** | Clear all of the options except for those specified. For example, if a group contains members A, B, C, and D, to remove all members except for B, use the command `select member B`. |
| **unselect** | Remove an option from an existing list. For example, if a group contains members A, B, C, and D, to remove only member B, use the command `unselect member B`. |
| **append** | Add an option to an existing multi-option table value. |
| **clear** | Clear all the options from a multi-option table value. |
| **get** | List the configuration of the current table entry, including default and customized values. |
| **show** | Show the configuration. Only values that are not set to default values are shown. |
| **next** | Save changes to the table entry and exit the `edit` command so that you can configure the next table entry. |
| **abort** | Exit the command without saving. |
| **end** | Save the configuration and exit the current `config` command. |

<!-- page 89 -->

## Permissions

Administrator (or access) profiles control what CLI commands an administrator can access by assigning read, write, or no access to each area of FortiOS. For information, see Administrator profiles on page 3600.

Read access is required to view configurations. Write access is required to make configuration changes. Depending on your account's profile, you may not have access to all CLI commands. To have access to all CLI commands, an administrator account with the *super_admin* profile must be used, such as the *admin* account.

Accounts assigned the *super_admin* profile are similar to the root administrator account. They have full permission to view and change all FortiGate configuration options, including viewing and changing other administrator accounts.

To increase account security, set strong passwords for all administrator accounts and change the passwords regularly. See Default administrator password on page 3662 and Password policy on page 3585 for more information.
