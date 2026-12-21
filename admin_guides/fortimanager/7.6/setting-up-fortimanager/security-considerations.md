---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Setting up FortiManager"
title: "Security considerations"
pages: [25, 37]
---

# Security considerations

<!-- page 25 -->

You can take steps to prevent unauthorized access and restrict access to the GUI. This section includes the following information:

- Restricting GUI access by trusted host on page 26

- Trusted platform module support on page 26

- Self-encrypting drives on page 27

- Boot integrity protection on page 32

- Real time file system integrity checking on page 36

- Other security considerations on page 36

<!-- page 26 -->

## Restricting GUI access by trusted host

To prevent unauthorized access to the GUI you can configure administrator accounts with trusted hosts. With trusted hosts configured, the administrator user can only log into the GUI when working on a computer with the trusted host as defined in the administrator account. You can configure up to ten trusted hosts per administrator account. See Administrators on page 1118 for more details.

## Trusted platform module support

On supported FortiManager hardware devices, the Trusted Platform Module (TPM) is used to protect system against malicious attacks.

The dedicated module hardens the FortiManager by storing your `master-encryption-password` which is created when the private data encryption feature is enabled.

By default, the TPM is disabled. To enable it, you must enable `private-data-encryption` and set the 32 hexadecimal digit `master-encryption-password`.

When private data encryption is enabled, the `master-encryption-password` is used to generate a primary key which encrypts and protects the individual passwords stored on the FortiManager (for example, FortiManager Admin passwords, HA passwords, SNMP passwords, and others). These individual passwords are not stored within the TPM themselves.

The primary key is never displayed in the FortiManager backup file or the system CLI, thereby obscuring the information and leaving the encrypted information in the TPM.

The TPM module does **not** encrypt the FortiManager disk drive or protect sensitive data contained in managed FortiGate configurations that are stored in FortiManager databases.

**Models that support TPM:**

The following models support TPM as of the release of FortiManager7.6.9. See the FortiManager Release Notes for information about which models are supported on FortiManager7.6.9.

- FMG_200G

- FMG_400G

- FMG_410G

- FMG_1000G

- FMG_3100G

- FMG_3700G

- FMG_3750G

For more information, see the FortiManager Data Sheet.

<!-- page 27 -->

### Configuration backups and migrations

The primary key binds the encrypted backup file to a specific FortiManager unit and never leaves the TPM. When backing up the configuration, the TPM uses the key to encrypt the master-encryption-password in the FortiManager backup file. When restoring a configuration that includes a TPM protected master-encryption-password:

- If TPM is enabled but has a different master-encryption-password than the FortiManager backup file, then the configuration cannot be restored.

- If TPM is enabled and the master-encryption-password is the same in the FortiManager backup file, then the configuration can be restored.

For information on backing up and restoring the configuration, see Backing up the system on page 74 and Restoring the configuration on page 78.

The master-encryption-password is also required when migrating the configuration, regardless if TPM is available on the other FortiManager model. For more information, see

Migrating the configuration on page 79.

**To check if your FortiManager device has a TPM:**

Enter the following command in the FortiManager CLI:

```
diagnose hardware info
```

The output in the CLI includes `### TPM info`, which displays if the TPM is detected (enabled), not detected (disabled), or not available.

**To enable TPM and input the master-encryption-password:**

Enter the following command in the FortiManager CLI:

```
config system global
   set private-data-encryption enable
end
Please type your private data encryption key (32 hexadecimal numbers):
********************************
Please re-enter your private data encryption key (32 hexadecimal numbers) again:
********************************
Your private data encryption key is accepted.
```

## Self-encrypting drives

The following type of key is supported for SED in FortiManager:

- **Encryption key**: This key can only be changed/created by the user. Exercise caution when changing the encryption key because all of the data previously written to the drive will now be read and decrypted using the new key; therefore, it will become unrecoverable if the user forgets the new key during restoration. However, this is an effective technique for rendering data on the disk unusable and unreadable. It is referred to as an auto-lock feature, which is useful if a drive has to be repurposed (used in a different application where the data is neither required nor wanted) or scrapped.

The SED features are only available using the CLI, not the GUI.

<!-- page 28 -->

**Models that support SED:**

The following models support self-encrypting drives (SED) as of the release of FortiManager7.6.9. See the FortiManager Release Notes for information about which models are supported on FortiManager7.6.9.

- FortiManager-410G

- FortiManager-1000G

- FortiManager-3100G

- FortiManager-3750G

### Auto-lock feature

To protect the disk's contents, assign the SED encryption key after RAID has been setup. The disk's contents are protected if plugged into a system unless the encryption key is known and the system supports a similar RAID controller.

**To use the auto-lock feature:**

**1.** After RAID setup, enter the following command in the FortiManager CLI:

```
diagnose system disk sed {sed-key}
```

The key requires 8-32 characters, and it must include upper case, lower case, number, and special character (excluding '\).

If a foreign SED disk is installed, this disk will be unavailable due to auto-lock feature.

### Cryptographic erase

To quickly and securely dispose of disks, you can format the drives from the CLI and then use the auto-lock feature.

**To complete a cryptographic erase:**

**1.** In the FortiManager CLI, enter the following command:

```
execute format disks {raid-level}
```

**2.** In the FortiManager CLI, apply the auto-lock by entering the following command:

```
diagnose system disk sed {sed-key}
```

**To change the SED key:**

**1.** When the SED key has been set, it can be changed by entering the following command in the FortiManager CLI:

```
diagnose system disk sed {new-sed-key} {old-sed-key}
```

<!-- page 29 -->
### Examples

**SED feature disabled**

```
diagnose system raid status
Storcli RAID:
RAID Level: Raid-50
RAID Status: OK
RAID Size: 52156GB
File System: ext4 51337GB
SED Encryption: Disabled
Groups: 2
Disk
      1:
                   OK
                          3724GB
                                    Group-1
Disk
      2:
                   OK
                          3724GB
                                    Group-1
Disk
      3:
                   OK
                          3724GB
                                    Group-1
```

If there are non-SED disks, they are displayed in the output. For example:

```
diagnose system raid status
Storcli RAID:
RAID Level: Raid-50
RAID Status: OK
RAID Size: 52156GB
File System: ext4 51337GB
SED Encryption: Disabled
Groups: 2
Disk
      1:
                   OK
                          3724GB
                                    Group-1
Disk
      2:
                   OK
                          3724GB
                                    Group-1
                                              non-SED
Disk
      3:
                   OK
                          3724GB
                                    Group-1
```

**SED feature enabled**

**1.** Use the following command to provide the SED key:

```
diagnose system raid sed {sed-key}
```

| **Variable** | **Description** |
|---|---|
| sed-key | SED encryption key. 8-32 chars, must include upper case, lower case, number and special chars (exclude '\). |

**2.** Use the following command to verify SED encryption status:

```
diagnose system raid status
Storcli RAID:
RAID Level: Raid-50
RAID Status: OK
RAID Size: 22353GB
File System: ext4 22001GB
SED Encryption: Enabled
Groups: 2
Disk
      1:
                   OK
                          3724GB
                                    Group-1
Disk
      2:
                   OK
                          3724GB
                                    Group-1
Disk
      3:
                   OK
                          3724GB
                                    Group-1
Disk
      4:
                   OK
                          3724GB
                                    Group-1
Disk
      5:
                   OK
                          3724GB
                                    Group-2
```

<!-- page 30 -->
**Changing the SED key**

**1.** In this example, the SED key is initially set to `Qq1!Qq1!` using the following command:

```
diagnose system raid sed {sed-key}
```

For example:

```
diagnose system raid sed Qq1!Qq1!
OK
diagnose system raid status
Storcli RAID:
RAID Level: Raid-50
RAID Status: OK
RAID Size: 21.83T
File System: ext4 21.49T
SED Encryption: Enabled
```

**2.** The SED key is later changed to `Ee3#Ee3#` using the following command:

```
diagnose system raid sed {new-sed-key} {old-sed-key}
```

For example:

```
diagnose system raid sed Ee3#Ee3# Qq1!Qq1!
OK
diagnose system raid status
Storcli RAID:
RAID Level: Raid-50
RAID Status: OK
RAID Size: 21.83T
File System: ext4 21.49T
SED Encryption: Enabled
```

### Working with SED-based systems

**To replace an SED disk:**

You can replace disks that supports SED feature, regardless of brand, however it's optimal to use the same specification of hard drive in the existing array. The new disk will be automatically rebuilt by the system and it will have the same SED key used by the existing system. This will be transparent for the user.

<!-- page 31 -->

**To reformat after an SED-enabled RAID failure:**

If an SED-enabled RAID failure occurs, formatting the drives will effectively clear the SED key. Thus, the user can assign an SED key. For example, see below.

```
FMG-410G # diagnose system raid status
Storcli RAID:
RAID Level: Raid-50
RAID Status: Failed
RAID Size: 22353GB
File System: ext4 22001GB
SED Encryption: Enabled
Groups: 2
Disk
      1:
                   OK
                          3724GB
                                    Group-1
Disk
      2:
                   OK
                          3724GB
                                    Group-1
Disk
      3:
                   OK
                          3724GB
                                    Group-1
Disk
      4:
                   OK
                          3724GB
                                    Group-1
Disk
      5:
                   OK
                          3724GB
                                    Group-2
Disk
      6:
                   OK
                          3724GB
                                    Group-2
Disk
      7:
               Unused
                          3724GB
Disk
      8:
               Unused
                          3724GB
                                    Group-2
FMG-410G # execute format disk 50
This operation will format hard disk to ext4 filesystem.
Do you want to continue? (y/n)y
Resetting ...
login as: admin
Keyboard-interactive authentication prompts from server:
| Password:
End of keyboard-interactive prompts from server
FMG-410G # diagnose system raid status
Storcli RAID:
RAID Level: Raid-50
RAID Status: OK
RAID Size: 22353GB
File System: ext4 22001GB
SED Encryption: Disabled
Groups: 2
Disk
      1:
                   OK
                          3724GB
                                    Group-1
Disk
      2:
                   OK
                          3724GB
                                    Group-1
Disk
      3:
                   OK
                          3724GB
                                    Group-1
Disk
      4:
                   OK
                          3724GB
                                    Group-1
Disk
      5:
                   OK
                          3724GB
                                    Group-2
Disk
      6:
                   OK
                          3724GB
                                    Group-2
Disk
      7:
                   OK
                          3724GB
                                    Group-2
Disk
      8:
                   OK
                          3724GB
                                    Group-2
```

<!-- page 32 -->
**To move SED-enabled disks to a new physical chassis:**

In situations where SED-enabled disks need to be moved (re-homed) to a new physical chassis, the process will require additional steps. See below.

**1.** On the target unit, install the same build as the source unit. Install SED capable drives and setup the RAID similar to that of the source unit, and then enable SED using the same key as that of the source unit. **2.** Shutdown both units and remove the drives from their respective chassis. **3.** Move the source drives and install them to the target chassis.

## Boot integrity protection

FortiManager uses two security features to protect the system from loading tampered or malicious code during the early stages of the boot process. These features operate in two phases of the boot process:

**1.** UEFI Secure Boot: The BIOS/UEFI firmware verifies that the EFI image on the system's boot storage (FortiBootLoader) is signed with a trusted certificate and key before allowing it to run. UEFI Secure Boot is always enforced when supported by the hardware, and it is not configurable. If the hardware does not support UEFI Secure Boot, this phase is skipped. **2.** FortiBootLoader security levels: FortiBootLoader verifies the FortiManager image files against a security level. These security levels (0, 1, and 2) are configurable on supported models.

**Models that support boot integrity protection features**

The following FortiManager models support boot integrity protection features as of the release of FortiManager 7.6.9.

- FMG-410G

- FMG-1000G

- FMG-3100G

- FMG-3750G

See the FortiManager Release Notes for information about which models are supported on FortiManager 7.6.9.

### UEFI Secure Boot

UEFI Secure Boot runs after the EFI image (FortiBootLoader) is loaded into memory. The BIOS/UEFI firmware performs the following:

- A signature check to validate the signature format of the FortiBootLoader.

- A hash check comparing the calculated hash value with the trusted (decrypted) hash value.

The BIOS verifies that the FortiBootLoader matches the correct certificates and keys that it trusts. An unsigned EFI image is executed only if its SHA256 hash matches a record in the trusted database (db) and is not present in the deny list (dbx).

If the FortiBootLoader does not match the trusted certificates, UEFI Secure Boot displays a Secure Boot banner and halts the system from booting further. Because the FortiBootLoader is normally installed on on-board flash storage (SATA-DOM or similar), UEFI Secure Boot protects against the bootloader being physically replaced with one that contains a different or malicious operating system.

<!-- page 33 -->

**To view the UEFI Secure Boot status:**

**1.** In the FortiManager CLI, enter the following command:

```
get system status
```

The `Secure Boot` status indicates if UEFI Secure Boot is enabled or disabled for the device.

The `Secure Boot` status cannot be changed.

| **Secure Boot status** | **Description** |
|---|---|
| `Enabled` | UEFI Secure Boot is present and enforced on the hardware. |
| `Disabled` | The hardware supports FortiBootLoader security levels but not UEFI Secure Boot (for example, FAZ-3510G). |
| `Secure Boot` status not included in the `get system` `status` ouput | The hardware does not support FortiBootLoader security levels or UEFI Secure Boot. |

For example:

```
# get system status
Version: vx.x.x-buildxxxx xxxxxx (GA)
Secure Boot: Enabled
Security Level: 2
Image Signature: Image is GA Certified
```

### FortiBootLoader security levels

FortiBootLoader verifies each file of the FortiManager operating system (flatkc, rootfs.gz, and the AV and IPS engine) to ensure it matches the secure hash indicated by its certificate. If a file does not match, FortiBootLoader prevents the OS from booting and displays an error on the unit's direct console port. FortiBootLoader continues to boot the pre-existing valid OS, unless there is none available. If no pre-existing valid OS is available, the hardware is inoperable.

The outcome of this signature and integrity check depends on the FortiBootLoader security level and the certificate authority that signed the file. The following table summarizes the use cases and the potential outcome based on the security level.

| **Use case** | **Certificate signed by** | **Outcome based on security level** |
|---|---|---|

| **Fortinet CA** | **Third-party** **CA** | **Level 2** | **Level 1** | **Level 0** |
|---|---|---|---|---|

| **GA-Certified** | Yes | Yes | Accept | Accept | Accept |
|---|---|---|---|---|---|

<!-- page 34 -->

| **Use case** | **Certificate signed by** | **Outcome based on security level** |
|---|---|---|

| **Fortinet CA** | **Third-party** **CA** | **Level 2** | **Level 1** | **Level 0** |
|---|---|---|---|---|

| (GA firmware, Beta firmware, Top3 final builds) |  |  |  |  |  |
|---|---|---|---|---|---|
| **Non-GA certified** (Special builds: Top3 and NPI quick builds) | Yes | No | Warning | Accept | Accept |
| **Interim and Dev builds,** **or unknown build** | No | Yes or No | Reject | Warning | Accept |

The FortiBootLoader security levels are described in more detail below:

### Level 2

At level 2, FortiManager requires all file signatures to match their secure checksums as indicated on both the Fortinet CA-signed and the third-party CA-signed certificates.

If the FortiManager software image file;

- is signed by both the Fortinet and third-party CA, FortiManager can run normally.

- has a Fortinet CA signed certificate but no third-party signed certificates, FortiManager runs but displays a warning in the GUI and CLI.

- has no valid certificate signed by the Fortinet CA, FortiManager is not allowed to run.

On FortiManager models that support the FortiBootLoader security level feature, the security level is defaulted to level 2. See Models that support boot integrity protection features on page 32.

### Level 1

At level 1, FortiManager only requires a valid Fortinet CA signature.

- Images with a valid Fortinet CA signature are accepted.

- Images without a valid Fortinet CA signature run but display a warning in the GUI and CLI.

### Level 0

Level 0 disables code integrity verification, so any image is allowed to boot. This level is not recommended for production environments.

**To view the current security level:**

**1.** In the FortiManager CLI, enter the following command:

```
get system status
```

<!-- page 35 -->
The `Security Level` indicates the current FortiBootLoader security level. The `Image Signature` indicates the certification status of the installed image. For example:

```
# get system status
Version: vx.x.x-buildxxxx xxxxxx (GA)
Secure Boot: Enabled
Security Level: 2
Image Signature: Image is GA Certified
```

If the hardware does not support boot integrity protection features, the `Security Level` and `Secure Boot` fields are not included in the `get system status` output. See Models that support boot integrity protection features on page 32.

**To change the security level:**

Direct console access to the unit is required in order to change the security level settings.

**1.** Reboot the device. **2.** When `Press any key to display configuration menu...` appears, press any key. **3.** From the configuration menu, open `System configuration and information`. **4.** From the system configuration and information menu, open `Set security level`. **5.** Select the security level. **6.** Continue the boot process.

For example:

```
Version 2.20.1271. Copyright (C) 2023 American Megatrends, Inc.
BIOS Date: 06/30/2023 Ver: C1820J0B
Press <DEL> or <ESC> to enter setup.
FortiBootLoader
Loading Device Drivers
FortiAnalyzer-410G (21:52-07.17.2023)
Ver:00030003
Serial number:FMG*************
Total RAM: 32768MB
Boot up, boot device capacity: 15272MB.
Press any key to display configuration menu...   <<============= Press any key when this message
is displayed
......
[C]:  Configure TFTP parameters.
[R]:  Review TFTP parameters.
[T]:  Initiate TFTP firmware transfer.
[F]:  Format boot device.
[B]:  Boot with backup firmware and set as default.
[I]:  System configuration and information.
[Q]:  Quit menu and continue to boot.
[H]:  Display this list of options.
Enter C,R,T,F,B,I,Q,or H:
[T]:  Set menu timeout.
[U]:  Set security level.
[Q]:  Quit menu and continue to boot.
[H]:  Display this list of options.
Enter T,U,Q,or H:
[0]:  Level 0
[1]:  Level 1
[2]:  Level 2
Enter security level setting [1]:2
```

<!-- page 36 -->
## Real time file system integrity checking

Real time file system integrity checking has 2 main purposes.

**1.** Prevent unauthorized modification of important binaries. **2.** Detect unauthorized binaries and prevent them from running.

**How it works**

When the FortiManager boots, the system performs a BIOS level integrity check on important internal files. These files are signed and BIOS verifies their signature against their certificates.

Once these files are verified to be authentic, the BIOS can boot the root filesystem and other executables and libraries. Once loaded, real time protection begins. The important executables and binaries are protected from write access and any sort of modifications. Also, it blocks the kernel from loading any modules . Any unauthorized loading of modules will be blocked. If violations are found, logs are triggered.

A hash of all executable binaries and libraries are taken and stored in memory . When there is a hash mismatch when attempting to run a binary, that binary is blocked from running and the system is rebooted.

When there is a missing hash when attempting to run a binary, then the system will be rebooted.

## Other security considerations

Other security consideration for restricting access to the FortiManager GUI include the following:

- Configure administrator accounts using a complex passphrase for local accounts

- Configure administrator accounts using RADIUS, LDAP, TACACS+, or PKI

- Configure the administrator profile to only allow read/write permission as required and restrict access using read-only or no permission to settings which are not applicable to that administrator

- Configure the administrator account to only allow access to specific ADOMs as required

- Configure the administrator account to only allow access to specific policy packages as required.

<!-- page 37 -->

When setting up FortiManager for the first time or after a factory reset, the password cannot be left blank. You are required to set a password when the *admin* user tries to log in to FortiManager from GUI or CLI for the first time. This is applicable to a hardware device as well as a VM. This is to ensure that administrators do not forget to set a password when setting up FortiManager for the first time. After the initial setup, you can set a blank password from *System Settings >* *Administrators*.
