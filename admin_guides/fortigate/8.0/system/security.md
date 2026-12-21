---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "Security"
pages: [4489, 4522]
---

# Security

<!-- page 4489 -->

The following topics provide information about security:

- BIOS-level signature and file integrity checking on page 4489

- Real-time file system integrity checking on page 4494

- File system check timeout on page 4497

- Built-in entropy source on page 4500

- FortiGate VM unique certificate on page 4501

- Closed network VM license security on page 4502

- Encrypt configuration files in the eCryptfs file system on page 4504

- FIPS-CC mode and OpenSSL FIPS provider on page 4504

- Enhanced administrator password security on page 4506

- Black box for FortiGate on page 4508

- DoS protection on page 4511

- Fortinet Security Module and Application Domain Mandatory Access Control on page 4514

- MACsec support for FortiGate Rugged Models with hardware switch on page 4518

- Post-Quantum Cryptography in FortiOS on page 4518

- FortiOS memory protection: ASLR, KASLR, PIE, and RELRO on page 4520

## BIOS-level signature and file integrity checking

The BIOS-level signature and integrity checking includes several checks that occur during different stages.

| **Stage** | **Checks** |
|---|---|
| BIOS-level signature and integrity check during file upload | Dually-signed images such as the firmware image, AV engine file and IPS engine file are verified during file upload while FortiOS is running. |
| BIOS-level signature and integrity check during the boot process | Dually-signed images such as the firmware image, AV engine file and IPS engine file are verified during the boot process before the kernel is mounted. |
| BIOS-level file integrity check during bootup as files are mounted | Signed hashes of important files related to the kernel, filesystems and AV/IPS engines and executables are verified during bootup as they are mounted and loaded into user space. |

Each FortiOS GA firmware image, AV engine file, and IPS engine file are dually-signed by the Fortinet CA and a third-party CA.

Signature checking occurs when the FortiOS firmware, AV, and IPS engine files are uploaded. This allows the FortiGate to either warn users of potential risks involved with uploading an unauthenticated file, or block the file upload depending on the BIOS security level.

<!-- page 4490 -->

During the boot process before the kernel is loaded, the BIOS also verifies that each file matches their secure hash as indicated by their certificates. Users are warned when there is a failed integrity check, and the system may be prevented from booting depending on the severity and the BIOS security level.

Once the signature check passes, important files are extracted, mounted and loaded into user space during the bootup. All the important files are verified against their signed hashes to validate the integrity of the files before they can be mounted or loaded into user space. The hash file containing hashes of all executables and shared libraries is also verified to ensure the integrity of the file before the individual hashes are loaded into memory.

When the system is started, real-time protection kicks in. See Real-time file system integrity checking on page 4494 for more details.

### BIOS-level signature and integrity check on firmware images

The outcome of the signature and integrity check during file upload and boot process depends on the security level configured in BIOS and the certificate authority that signed the file.

The security levels on the BIOS are:

| **FortiOS level** | **Behavior** |
|---|---|
| High | FortiOS and BIOS only accept certified images. |
| Low | FortiOS and BIOS only accept certified images without a warning and un-certified images with a warning |

The following table summarizes the use cases and the potential outcome based on the security level.

| **Use case** | **Certificate signed by** | **Outcome based on security** **level** |
|---|---|---|

| **Fortinet CA** | **Third-party** **CA** | **Level High** | **Level Low** |
|---|---|---|---|

| GA-Certified (GA firmware, Beta firmware, Special Technical Support final builds) | Yes | Yes | Accept | Accept |
|---|---|---|---|---|
| Non-GA certified (Special builds: Special Technical Support and NPI quick builds) | Yes | No | Warning | Accept |
| Interim and Dev builds, or unknown build | No | Yes or No | Reject | Warning |

On newer device models, there is a Signed Firmware LED light indicating High or Low BIOS security level.

On FortiGates without supported BIOS security levels, the device acts like security level High. For example, on a FortiGate-VM that does not have BIOS, the security level is defaulted to level High.

Platforms with old BIOS versions will support security levels 0, 1, and 2, while FortiOS will support levels High and Low. BIOS level 2 will correspond to the behaviors in Level High, and BIOS level 0 and 1 will correspond to behaviors in Level Low.

<!-- page 4491 -->

Security levels can be verified using the command `get system status`.

### Examples of BIOS-level signature and integrity check during file upload

The following examples outline the different use cases when upgrading firmware and AV files on a FortiGate model that supports BIOS security levels, and a FortiGate model that does not support BIOS security levels.

For more information, see the Firmware & Registration on page 4203 section and Manual updates on page 4410.

### Upgrading on a device with BIOS security levels

The following use cases are applicable when upgrading firmware and AV files on a FortiGate with BIOS security levels. Firmware is upgraded using the *System > Firmware & Registration* page, and AV files are upgraded using the *System > FortiGuard* page.

| **Security** **Level** | **Use case** | **Behavior** |
|---|---|---|
| High | Load certified GA image in TFTP in boot menu | FortiGate boots up without warning messages. |
| High | Restore certified GA image in CLI | FortiGate boots up without warning messages. |
| High | Load certified non-GA image in TFTP in boot menu | FortiGate boots up with a warning message: `Warning: Non GA FOS image!` |
| High | Restore certified non-GA image in CLI | FortiGate displays a warning upon upload: `Warning: This firmware image is no GA certified!` FortiGate boots up with a warning message: `Warning: Non GA FOS image!` |
| High | Load un-certified interim image in TFTP in boot menu | The upload is blocked. A warning is displayed: `Checking image… This firmware image is not` `certified!` `Aborting firmware installation. Please power cycle.` `System halted.` |
| High | Restore un-certified interim image in CLI | The upload is blocked. A warning is displayed: `Image verification failed!` |
| **Security** **Level** | **Use case** | **Behavior** |
|  |  | `…` |
| Low | Load certified GA or non-GA image in TFTP in boot menu | FortiGate boots up without warning messages. |
| Low | Restore certified GA or non-GA image in CLI | FortiGate boots up without warning messages. |
| Low | Load un-certified interim image in TFTP in boot menu | FortiGate outputs a warning message, but the upload is allowed to proceed: `Warning: Image decode failed. Try to continue under` `security level 1…` `OK` `This firmware image is not certified!` `Save as Default firmware/Backup firmware/Run image` `without saving [D/B/R]?` After boot up: `System file integrity init check failed!` |
| Low | Restore un-certified interim image in CLI | FortiGate outputs a warning message, but the upload is allowed to proceed: `Image verification failed!` `...` `Please continue only if you understand and are` `willing to accept the risks.` `Do you want to continue? (y/n)` During boot up: `Warning: FOS is not authenticated! Continue booting` `under security level 1...` `Initializing firewall...` After boot up: `System file integrity init check failed!` |

<!-- page 4492 -->

### Upgrading on a device without BIOS security levels

The following use cases are applicable when upgrading firmware and AV files on a FortiGate without BIOS security levels. Firmware is upgraded using the *System > Firmware & Registration* page, and AV files are upgraded using the *System > FortiGuard* page. A FortiGate 60F is used in these examples and acts like it has security level 1.

<!-- page 4493 -->

When upgrading from 7.2.4 to 7.4.0 with a dually-signed firmware image, FortiOS verifies the certificates and accepts the image.

When upgrading from 7.2.4 to 7.4.0 with an unsigned firmware image in the GUI, FortiOS is unable to verify the certificates and the image fails verification. A warning dialog is displayed indicating that *This firmware failed* *signature validation*, but the user can click *Continue* to use the firmware.

When running 7.4.0 and uploading an unsigned AV engine file on the *System > FortiGuard* page, FortiOS is unable to verify the certificates and the file fails verification. A warning dialog is displayed indicating that *This* *package file has no signature for validation*, but the user can click *OK* to use the file.

### BIOS-level file integrity check on important file-system and object files

During bootup, the kernel is required to verify the signed hashes of important file-system and object files. This prevents unauthorized changes to file-systems to be mounted and other unauthorized objects to be loaded into user space on bootup.

This verification does not depend on the security level of the device. The verification will always run when the firmware image type is a GA, SA, Beta, or Top3 image. If the signed hash verification fails, the system will halt during bootup.

### Example

Upon detection of an altered IPS library file upon bootup, the system will halt as follows:

```
FortiGate-60F (18:03-01.27.2017)
Ver:05000012
Serial number: FGT60FTK1804xxxx
CPU: 1000MHz
Total RAM: 2 GB
Initializing boot device...
Initializing MAC... nplite#0
Please wait for OS to boot, or press any key to display configuration menu......
Booting OS...
Reading boot image... 2891501 bytes.
Initializing firewall...
fos_ima: System Integrity check failed....
CPU3: stopping
CPU1: stopping
CPU0: stopping
```

The exact display in the CLI may vary depending on the device model, security level, or reasons for the failed verification.

<!-- page 4494 -->

## Real-time file system integrity checking

Real-time file system integrity checking has two main purposes:

- Prevent unauthorized modification of important binaries.

- Detect unauthorized binaries and prevent them from running.

### How it works

A hash of all executable binary files and shared libraries are taken during image build time. The file containing these hashes, called the executable hash, is also hashed. This new hash is signed together with other important files like the FortiOS firmware, AV and IPS engine files.

When the FortiGate boots, the system performs a BIOS level integrity check on the firmware image, the AV engine file, and the IPS engine file. These files are signed by the process described in BIOS-level signature and file integrity checking on page 4489, and the BIOS verifies their signature against their certificates. The hash of the executable hash will also follow the BIOS-level signature and integrity check during the boot process, to prevent any unauthorized changes from being loaded.

Once these files are verified to be authentic, the BIOS can extract and boot the root filesystem and other executables and libraries, which then go through another file integrity check.

Once the file integrity checks passes, the corresponding hashes of every executable and shared library can be extracted from the executable hash and loaded into memory. The system is started and real-time protection begins.

The important executables and binaries are protected from write access and any modifications. It also blocks the kernel from loading any modules. Any unauthorized loading of modules is blocked. If violations are found, logs are triggered.

When each executable and shared library is initialized, it will be verified against its respective hashes to ensure integrity. If there is a hash mismatch when attempting to run a binary, that binary is blocked from running, and the system is rebooted. A log will be generated with ID 20234.

If there is a missing hash when attempting to run a binary, then the system is rebooted. A log will be generated with ID 20223.

The system also runs a periodic check to verify the integrity of important binaries and AV and IPS engines.

### Log summary

The following logs are recorded when specific actions take place.

| **Log** | **Description** |
|---|---|
| 20230 - LOG_ID_SYS_ SECURITY_WRITE_VIOLATION 432 | The root filesystem is read only. Any modification triggers this log. |
| **Log** | **Description** |
| 20231 - LOG_ID_SYS_ SECURITY_HARDLINK_ VIOLATION 432 | An attacker trying to replace symlink triggers this log. |
| 20232 - LOG_ID_SYS_ SECURITY_LOAD_MODULE_ VIOLATION 433 | Only the kernel can load modules. Any unusual loading of modules triggers this log. |
| 20233 - LOG_ID_SYS_ SECURITY_FILE_HASH_ MISSING 434 | File hashes are generated for legitimate files during bootup. If a hash cannot be found, the file may be suspicious as it could be a new routine inserted by an attacker. The binary is blocked. |
| 20234 - LOG_ID_SYS_ SECURITY_FILE_HASH_ MISMATCH 434 | File hashes are generated for legitimate files during bootup. If a hash does not match when the file is exercised, it is an indication that it could have been modified by an attacker. The system is rebooted. |

<!-- page 4495 -->

### Detection examples

### Example 1: system reboots due to mismatched hash

```
fos_ima: fos_process_appraise 110: Executable File(/bin/node) doesn't match previous hash, it has
been changed
Restarting system.
…
fos_ima: fos_process_appraise 110: Executable File(/lib/libc.so.6) doesn't match previous hash, it
has been changed
Restarting system.
…
```

Logs similar to the following are captured:

```
date="2023-06-16" time="12:01:44" id=7245222014288399309 bid=471609558 dvid=6533 itime=1686909705
euid=3 epid=3 dsteuid=3 dstepid=3 logver=604132092 logid="0100020234" type="event"
subtype="system" level="alert" msg="Hash of executable file(/bin/init) doesn't match the
previous." logdesc="Integrity check of Run/loading Excutable File failed without Integrity
measure" severity="alert" eventtime=1686909705825483706 tz="+0200" devid="xxxxxxxxx" vd="root"
devname="xxxxxxxxx"
date="2023-06-15" time="09:57:54" id=7244819017507013700 bid=470303007 dvid=1431 itime=1686815875
euid=3 epid=3 dsteuid=3 dstepid=3 logver=604132092 logid="0100020234" type="event"
subtype="system" level="alert" msg="Hash of executable file(/lib/libc.so.6) doesn't match the
previous." logdesc="Integrity check of Run/loading Excutable File failed without Integrity
measure" severity="alert" eventtime=1686815874936267770 tz="+0200" devid=" xxxxxxxxx " vd="root"
devname=" xxxxxxxxx”
```

<!-- page 4496 -->
### Example 2: suspected compromise due to an observed indicator of compromise (IoC)

```
fos_ima: fos_process_appraise 99: Suspicous Executable File(/data2/libcrashpad.so) is missing hash
…
fos_ima: fos_process_appraise 99: Suspicous Executable File(/data2/flatkc_info) is missing hash
…
```

No logs are found.

### Corrective action

In the previous examples where a mismatched or missing hash occurs, alert technical support straight away so that they may gather information to start a forensic analysis with our internal PSIRT team. There are two possible outcomes:

**1.** The firewall is reporting a false positive, in which a bug causes a mismatched or missing hash. Once verified by technical support, the corrective action may to be upgrade to a newer build where the bug is fixed **2.** An actual compromise has occurred, or is occurring. The system could be blocking an offending binary that causes the system to malfunction, or the system could reboot to protect itself from compromise.

In either case, contact technical support for further forensic analysis. If an IoC is detected and it is determined that the persistent threat resides on the FortiGate, a reflash and reload of the firmware may be recommended.

### Unauthorized firmware modification attempt reporting

In the rare event that unauthorized modification is detected in the firmware, the system will immediately log and report the modification attempt to FortiGuard through a secure channel. Payloads are encrypted to ensure the security of the transferred information. Information about the attempted modification of firmware helps Fortinet Inc. proactively investigate the incident and protect future malicious attempts at compromising the system.

After reporting the modification attempt, the FortiGate real-time file system integrity checking feature continues with the required actions based on the assessed threat. This may involve reverting the change and rebooting the firewall to mitigate the threat.

### Example

This example demonstrates when an attempt to alter files in the 'bin' directory was made by a threat actor.

**Captured log:**

```
1: date=2024-02-16 time=18:29:15 eventtime=1708136955710925685 tz="-0800" logid="0100020230"
type="event" subtype="system" level="alert" vd="vd1" logdesc="Write Permission Violation" msg="
[Write Violation: try to write readonly file](/bin/lspci)."
```

The FortiGate sends an encrypted report to FortiGuard with information about the affected platform and the Modification Attempt such as:

<!-- page 4497 -->

- FortiGate serial number

- Model number

- FortiOS firmware

- Type of modification attempt (such as *Write violation*)

- File path (such as */bin/lspci*)

- File size

- Time of access and modification

## File system check timeout

After an ungraceful shutdown, the log file system may require consistency checks before normal operation resumes. By default, FortiGate does not automatically run a file system check after an unexpected shutdown. Instead, administrators are notified that a scan is recommended.

When an administrator logs in after an ungraceful shutdown, a warning message is displayed in the CLI:

```
WARNING: File System Check Recommended! Unsafe reboot may have caused inconsistency in disk drive.
It is strongly recommended that you check file system consistency before proceeding.
Please run 'execute disk scan 17'
Note: The device will reboot and scan during startup. This may take up to an hour
```

### Configuring the file system check timeout

You can configure how long FortiGate waits for a log file system check to complete during boot before continuing startup.

```
config system global
    set log-fsck-timeout <integer>
end
```

| **Option** | **Description** |
|---|---|
| `log-fsck-timeout <integer>` | Maximum number of seconds that FortiGate waits for the file system check to complete before continuing the boot process(0 - 3600, default = 300). A value of 0 causes FortiGate to wait until the scan finishes. |

When a file system check is started after an unexpected shutdown, FortiGate begins the scan during boot. If the configured timeout expires before the scan completes, FortiGate continues booting and completes the scan in the background. Administrators can then access the system while the scan continues.

### Limitations during background scanning

While a background file system scan is running, the disk remains unavailable and some features are affected:

- Disk logging is unavailable. Memory logs remain available, and logs can still be forwarded to FortiAnalyzer, FortiGate Cloud, and other remote destinations.

- The IPS engine does not start.

<!-- page 4498 -->

- Web filter flow mode is paused because no IPSE worker is available. URL access is bypassed.

- SCIM client updates are not received.

- Federated upgrades are suspended.

These limitations are removed when the file system check completes.

### Example

In this example, an administrator selects *Reboot and check file system* after a power outage. FortiGate starts the file system check during boot, but the configured timeout (`log-fsck-timeout`) expires before the scan finishes. FortiGate completes bootup and continues the scan in the background.

**To initiate a file system check in the GUI:**

**1.** After a power outage, the following message is displayed:

**2.** Click *Reboot and check file system*. A confirmation dialog box is displayed:

**3.** Click *Confirm* to start the file system scan. After rebooting, FortiGate starts the file system check and attempts to finish the scan during bootup. However the configured timeout expires before the scan completes. FortiGate continues booting up and continues the scan in the background.

```
Booting OS...
Initializing firewall...
System is starting...
System file integrity init check failed!
Scanning /dev/sda1 timeout.
FortiGate-101F login: Background scanning on disk.
```

A log is added:

<!-- page 4499 -->

```
1: date=2025-08-14 time=17:15:33 devname="FortiGate-101F" devid="FG101FTK20000146"
eventtime=1755216932098384640 tz="-0700" logid="0100020212" type="event" subtype="system"
level="alert" vd="root" logdesc="Disk scan is needed" msg="Automatical disk scan for /dev/sda1
was timeout. It will be executed in background after system is started!"
```

**4.** While the scan runs in the background, administrators can log in to the GUI. A *File system scan in progress (<number>%)* message is displayed in the banner to report scan progress:

### Automatically running file system checks

You can enable automatic file system checks in both the GUI and CLI.

**To enable automatic file system checks in the GUI:**

**1.** Go to *System > Settings > Device*. **2.** In the *Start Up Settings* section, enable *Auto file system check*. **3.** Click *Apply*.

<!-- page 4500 -->

**To enable automatic file system checks using the CLI:**

```
config system global
   set autorun-log-fsck enable
end
```

## Built-in entropy source

FortiOS includes a built-in entropy source, which eliminates the need for a physical USB entropy token when booting up in FIPS mode on any platform. This enhancement continues to meet the requirements of FIPS 140-3 Certification by changing the source of entropy to CPU jitter entropy.

The `entropy-token` parameter under `config system fips-cc` is removed if the FortiGate is a SoC3, SoC4, or CP9 device.

**To verify that jitter entropy is used:**

**1.** Enable FIPS-CC mode, which will cause the FortiGate to reboot:

```
config system fips-cc
    set status enable
end
Please enter admin administrator password:********
Please re-enter admin administrator password:********
Warning: most configuration will be lost,
do you want to continue?(y/n) y
The system is going down NOW !!
Please stand by while rebooting the system.
Restarting system.
...
Reading boot image 2919154 bytes.
Initializing firewall...
System is starting...
FIPS-CC mode: Starting self-tests.
Running Configuration/VPN Bypass test...
                                              passed
Running AES test...
                                              passed
Running SHA1-HMAC test...
                                              passed
Running SHA256-HMAC test...
                                              passed
Running SHA384/512-HMAC test...
                                              passed
Running RSA test...
                                              passed
Running ECDSA test...
                                              passed
Running TLS1.1-KDF test...
                                              passed
Running TLS1.2-KDF test...
                                              passed
Running SSH-KDF test...
                                              passed
Running IKEv1-KDF test...
                                              passed
Running IKEv2-KDF test...
                                              passed
Running Primitive-Z test...
                                              passed
Running Firmware integrity test...
                                              passed
Running RBG-instantiate test...
                                              passed
Running RBG-reseed test...
                                              passed
Running RBG-generate test...
                                              passed
Self-tests passed
```

<!-- page 4501 -->
**2.** Verify the entropy token user event logs:

```
# execute log filter category event
# execute log filter field logid 0102038012
# execute log display
3 logs found.
3 logs returned.
1: date=2023-07-18 time=20:27:56 eventtime=1689737275853093806 tz="-0700" logid="0102038012"
type="event" subtype="user" level="notice" vd="root" logdesc="Seeding from entropy source"
user="system" action="reseeding" msg="Reseeding PRNG from JitterEnt entropy"
2: date=2023-07-18 time=20:26:56 eventtime=1689737146847643497 tz="-0700" logid="0102038012"
type="event" subtype="user" level="notice" vd="root" logdesc="Seeding from entropy source"
user="system" action="seeding" msg="Seeding PRNG from JitterEnt entropy"
3: date=2023-07-18 time=19:29:25 eventtime=1689733702417108422 tz="-0700" logid="0102038012"
type="event" subtype="user" level="notice" vd="root" logdesc="Seeding from entropy source"
user="system" action="seeding" msg="Seeding PRNG from JitterEnt entropy"
```

## FortiGate VM unique certificate

To safeguard against certificate compromise, FortiGate VM and FortiAnalyzer VM use the same deployment model as FortiManager VM where the license file contains a unique certificate tied to the serial number of the virtual device.

A hardware appliance usually comes with a BIOS certificate with a unique serial number that identifies the hardware appliance. This built-in BIOS certificate is different from a firmware certificate. A firmware certificate is distributed in all appliances with the same firmware version.

Using a BIOS certificate with a built-in serial number provides a high trust level for the other side in X.509 authentication.

Since a VM appliance has no BIOS certificate, a signed VM license can provide an equivalent of a BIOS certificate. The VM license assigns a serial number in the BIOS equivalent certificate. This gives the certificate an abstract access ability, which is similar to a BIOS certificate with the same high trust level.

### Sample configurations

Depending on the firmware version and VM license, the common name (CN) on the certificate will be configured differently.

<!-- page 4502 -->

| **License** | **Firmware** |
|---|---|

| **6.0** | **6.2 and later** |
|---|---|

| 6.0 | CN = FortiGate | CN = FortiGate |
|---|---|---|
| 6.2 and later | CN = FortiGate | CN = serial number |

**To view validated certificates:**

**1.** Go to *System > Certificates*. **2.** Double-click on a VM certificate. There are two VM certificates:

- *Fortinet_Factory* *Fortinet_Factory_Backup*

- 

The *Certificate Detail Information* window displays.

## Closed network VM license security

The CMS signature is verified immediately after the license is loaded. This ensures that the license is from FortiCare and confirms the authenticity of the license's contents and contracts, enhancing license integrity and customer trust.

**If a valid offline license with a CMS signature is loaded:**

```
FGVM2VTM22222222# get system status
Version: FortiGate-VM64-KVM v7.6.0,build9999,240524
First GA patch build date: 230509
Security Level: 0
Firmware Signature: not-certified
...
Serial-Number: FGVM2VTM22222222
License Status: Valid
License Expiration Date: 2024-08-02
VM Resources: 1 CPU/2 allowed, 1992 MB RAM
...
FGVM2VTM22222222# diagnose debug vm-print-license
SerialNumber: FGVM2VTM22222222
CreateDate: Wed Mar 20 18:47:49 2024
License expires: Fri Aug
                          2 00:00:00 2024
Expiry: 134
UUID: fdbf7aa999999999a9999aa578127e67
Default Contract: FMWR:6:20230802:20240804,ENHN:20:20230802:20240804,...,IPMC:6:20230802:20240804
Key: yes
Cert: yes
Key2: yes
Cert2: yes
Signature: yes
Model: 2V (6)
CPU: 2
MEM: 2147483647
VDOM license:
  permanent: 2
  subscription: 0
```

<!-- page 4503 -->
**If an old offline license without a CMS signature is loaded:**

```
FGVM2VTM22222222# get system status
Version: FortiGate-VM64-KVM v7.6.0,build9999,240524
First GA patch build date: 230509
Security Level: 0
Firmware Signature: not-certified
...
Serial-Number: FGVM2VTM22222222
License Status: Invalid
License Expiration Date: 2024-08-02
VM Resources: 1 CPU/2 allowed, 1992 MB RAM
...
FGVM2VTM22222222# diagnose debug vm-print-license
SerialNumber: FGVM2VTM22222222
CreateDate: Wed Aug
                     2 20:18:51 2023
License expires: Fri Aug
                          2 00:00:00 2024
Expiry: 365
UUID: fdbf7aa999999999a9999aa578127e67
Default Contract: FMWR:6:20230802:20240804,ENHN:20:20230802:20240804,...,IPMC:6:20230802:20240804
Key: yes
Cert: yes
Key2: yes
Cert2: yes
Model: 2V (6)
CPU: 2
MEM: 2147483647
VDOM license:
```

**If an offline license with a modified CMS signature is loaded the license is invalid and there is no signature:**

```
FGVM2VTM22222222# get system status
Version: FortiGate-VM64-KVM v7.6.0,build9999,240524
First GA patch build date: 230509
Security Level: 0
Firmware Signature: not-certified
...
Serial-Number: FGVM2VTM22222222
License Status: Invalid
License Expiration Date: 2024-08-02
VM Resources: 1 CPU/2 allowed, 1992 MB RAM
...
FGVM2VTM22222222# diagnose debug vm-print-license
SerialNumber: FGVM2VTM22222222
CreateDate: Wed Mar 20 18:47:49 2024
License expires: Fri Aug
                          2 00:00:00 2024
Expiry: 134
UUID: fdbf7aa999999999a9999aa578127e67
Default Contract: FMWR:6:20230802:20240804,ENHN:20:20230802:20240804,...,IPMC:6:20230802:20240804
Key: yes
Cert: yes
Key2: yes
Cert2: yes
Model: 2V (6)
CPU: 2
MEM: 2147483647
VDOM license:
  permanent: 2
  subscription: 0
```

<!-- page 4504 -->
## Encrypt configuration files in the eCryptfs file system

Configuration files are encrypted in the eCryptfs file system when the system reboots or shuts down, and are decrypted when the system boots up and has to load the configuration to CMDB.

If the device supports TPM, the 32 byte eCryptfs encryption key is randomly generated and stored in the TPM, like the private-data-encryption key. If the device does not support TPM, the key is generated by the cryptographically secure pseudorandom number generator (CSPRNG) and stored on the disk. See Trusted platform module support on page 4304 and TPM support for FortiGate-VM on page 5564 for more information.

## FIPS-CC mode and OpenSSL FIPS provider

When the device is in FIPS-CC mode, the OpenSSL FIPS provider is installed globally at startup, ensuring that any OpenSSL application is automatically compliant with FIPS regulations. An OpensSSL FIPS provider test (`ossl-fips-provider-test`) is added, and the self-test runs automatically at startup. The TLSv1.1 KDF self-test is removed.

The system defaults to the more secure TLSv1.2 and TLSv1.3 protocols instead of SSL3.0 and TLS1.1, and only Diffie-Hellman parameters of 2048 bits or higher are permitted, ensuring a robust security posture and aligning with industry standards.

When configuring a RADIUS server, *Authentication method* (`auth-type`) can only be set to *PAP* (password authentication protocol), and `transport-protocol` can only be set to `tls`.

<!-- page 4505 -->

**To manually run the OpenSSL FIPS provider self-test:**

```
# execute fips kat ossl-fips-provider-test
HMAC
                  : KAT_Integrity
                                         : Pass
HMAC
                  : Module_Integrity
                                         : Pass
SHA1
                  : KAT_Digest
                                         : Pass
SHA2
                  : KAT_Digest
                                         : Pass
SHA3
                  : KAT_Digest
                                         : Pass
AES_GCM
                  : KAT_Cipher
                                         : Pass
AES_ECB_Decrypt
                  : KAT_Cipher
                                         : Pass
RSA
                  : KAT_Signature
                                         : Pass
ECDSA
                  : KAT_Signature
                                         : Pass
ECDSA
                  : KAT_Signature
                                         : Pass
DSA
                  : KAT_Signature
                                         : Pass
TLS13_KDF_EXTRACT : KAT_KDF
                                         : Pass
TLS13_KDF_EXPAND
                  : KAT_KDF
                                         : Pass
TLS12_PRF
                  : KAT_KDF
                                         : Pass
PBKDF2
                  : KAT_KDF
                                         : Pass
SSHKDF
                  : KAT_KDF
                                         : Pass
KBKDF
                  : KAT_KDF
                                         : Pass
HKDF
                  : KAT_KDF
                                         : Pass
SSKDF
                  : KAT_KDF
                                         : Pass
X963KDF
                  : KAT_KDF
                                         : Pass
X942KDF
                  : KAT_KDF
                                         : Pass
HASH
                  : DRBG
                                         : Pass
CTR
                  : DRBG
                                         : Pass
HMAC
                  : DRBG
                                         : Pass
DH
                  : KAT_KA
                                         : Pass
ECDH
                  : KAT_KA
                                         : Pass
RSA_Encrypt
                  : KAT_AsymmetricCipher : Pass
RSA_Decrypt
                  : KAT_AsymmetricCipher : Pass
RSA_Decrypt
                  : KAT_AsymmetricCipher : Pass
Running OSSL-FIPS-TEST test...
                                               passed
```

<!-- page 4506 -->
## Enhanced administrator password security

The PBKDF2 hashing scheme with randomized salts is now used to store system administrator passwords on the FortiGate to enhance security. Previously the SHA256 hashing algorithm was used.

With this change, a new command is available to maintain FortiOS downgrade:

```
config system password-policy
    set login-lockout-upon-weaker-encryption {enable | disable}
end
```

| **Command** | **Description** |
|---|---|
| `login-lockout-upon-weaker-` `encryption {enable \|` `disable}` | Enable/disable system administrator login lockout after downgrade to FortiOS firmware that does not support safer passwords (default = disable). When disabled, system administrator passwords with SHA256 hash are kept after successfully converting to PBKDF2 hash. SHA256 hashed passwords are used after downgrading to a firmware version that does not support PBKDF2 hashed passwords. When enabled, system administrator passwords that are converted to PBKDF2 hash will immediately remove the SHA256 hashed password. Upon downgrading the FortiOS firmware to a lower version, where safer passwords are unsupported, the administrators will be locked out. |

When creating a new administrative user in FortiOS 7.6.1 or later, the PBKDF2 hashing scheme is used to store the password. When displayed in the CLI, the password is encoded with a prefix of `PB2`:

```
# config
          system
                  admin
(admin)# edit
               admin2
new entry 'admin2' added
(admin2)# set accprofile
                          super_admin
(admin2)# set vdom
                    root
(admin2)# set password 123456
(admin2)# show
config system admin
    edit "admin2"
        set accprofile "super_admin"
        set vdom "root"
        set password ENC
PB20jOHUbfWEI7eKFTnKkE/qBgE5md70OjpXqiHhHTxo78GnIZshrIq67dT1IUouJSxgEZ6NYeAdAS9vLHpZGlcpBmtfUbfFOa
6qKaVAN+F9CM=
    next
end
```

<!-- page 4507 -->
### Upgrade

**To view system administrator passwords before and after upgrade to FortiOS 7.6.1:**

**1.** Before upgrade to FortiOS 7.6.1 or later, view the encoded password. The encoded password shows a `SH2` prefix because it was hashed with the SHA256 algorithm:

```
# show
        system
                admin
config system admin
    edit "admin1"
        set accprofile "prof_admin"
        set vdom "root"
        set password ENC SH2RHqyB8gaEKC10dzpgU6lZg7YSpnb21wWLFOtqzMlpyKJZyyq3ISFYPyIL/s=
    next
end
```

**2.** Upgrade to FortiOS 7.6.1 or later. Each system administrator password hashed with SHA256 is stored on FortiGate until each system administrator successfully logs in to FortiOS. If a system administrator does not log in to FortiGate after upgrading to FortiOS 7.6.1 or later, their password remains saved as the SHA256 hashed password. **3.** Log in to FortiOS. The password is converted to a PBKDF2 hashed password. **4.** View the encoded password. The encoded password shows a `PB2` prefix because it was hashed with the PBKDF2 algorithm:

```
FortiGate login: admin1
Password:
Verifying password...
$ show
        system
                admin
config system admin
    edit "admin1"
        set accprofile "prof_admin"
        set vdom "root"
        set password ENC
PB2a2X8D3DIt0gXbBXVdknLZb48BKrGTD50z//UrbpWAD5kpFdwqBKie0h8STxL6Db//wQ2ZWN/5FW3+DkX3+0nBE1RNbe
TKSVi18WcFmSPDQM=
    next
end
```

### Downgrade

To support downgrading to an older version that does not support the PBKDF2 hashed password, by default, the old SHA256 hashed password is still stored in the system after being converted to PBKDF2. This is controlled by the following setting that is disabled by default:

```
config system password-policy
    set login-lockout-upon-weaker-encryption disable
end
```

Downgrading will successfully restore the SHA256 hashed password and operations will continue uninterrupted.

<!-- page 4508 -->

FortiGate supports downgrading from 8.0 to 7.6. However, it does not support direct downgrade from 8.0 to 7.4 or below. Step through each minor version when downgrading (8.0 > 7.6 > 7.4).

If the `login-lockout-upon-weaker-encryption` option is enabled:

```
config system password-policy
    set login-lockout-upon-weaker-encryption enable
end
```

The SHA256 hashed password will be removed from the system as soon as it is converted to a PBKDF2 hashed password upon a successful login.

During a downgrade operation, the system will display the following warning:

```
# execute restore
                   image
                          ftp FGT_2601F-v7.6.0.F-build3401-FORTINET.out 172.16.106.105 username
password
This operation will replace the current firmware version and reboot the system!
Do you want to continue? (y/n)y
Please wait...
Connect to ftp server 172.16.106.105 ...
Get image from ftp server OK.
Verifying the signature of the firmware image.
Image verification OK!
Warning: Installing image v7.6.0 from v7.6.1 is not a recommended upgrade path. Continuing with
the upgrade may result in loss of configuration. Do you want to proceed?
Do you want to continue? (y/n)y
…
You are downgrading to a version that does not support safer passwords.
After downgrade, some administrative user (e.g., admin1) no longer will be able to login.
Do you want to continue? (y/n)
```

Administrators can choose to proceed or abort this downgrade.

Finally, if an administrator wants to restore the SHA256 hashed password for a downgrade, they can do the following:

**1.** Disable the `login-lockout-upon-weaker-encryption` option. **2.** Log out the current administrator. **3.** For each system administrator, log in to the FortiGate to generate the SHA256 hashed password by running the SHA256 hashing algorithm.

After administrator passwords are converted to PBKDF2 hashed passwords, loading the config file to an older version that does not support safer passwords will lock out the administrators.

## Black box for FortiGate

The black-box feature allows supported FortiGate models to capture and save information about the system at a regular interval inside encrypted debug logs stored on an NVMe drive on the FortiGate. The debug logs

<!-- page 4509 -->

capture system statuses, which can be used to troubleshoot unexpected problems, if they occur. The logs are encrypted with AES256 using a generated symmetric key that is stored in the TPM.

In order to decrypt the debug logs, you must export from FortiGate an encrypted version of the symmetric key, which is encrypted with the factory private key of the FortiGate. Only Fortinet Technical Support can decrypt the symmetric key using the public key known to Fortinet.

This feature is available only on FortiGate models with an NVMe drive and TPM, including:

- FortiGate 400G

- FortiGate 401G

- FortiGate 700G

- FortiGate 701G

- FortiGate 3000G

- FortiGate 3001G

- FortiGate 3500G

- FortiGate 3501G

- FortiGate 3800G

- FortiGate 3801G

### CLI syntax

```
config system global
  set black-box {enable* | disable}
  set black-box-interval <interval>
end
```

| **Option** | **Description** |
|---|---|
| black-box {enable* \| disable} | Enable or disable the black-box feature (default = enabled). |
| black-box-interval <interval> | Black-box recording interval, in seconds (default = 20). |

**To check if the black box is running:**

```
# diagnose debug black-box info
    Black box status: running
    Black box recording interval: 20 seconds.
```

**To upload black-box logs through TFTP:**

```
# diagnose debug black-box upload tftp <ip address> <log date> <log time>
```

Where:

- `ip address`: Address of the TFTP server

- `log date`: date in the format YYYYMMDD. For example, 2025/04/12 is 20250412

- `log time`: the hour of the log and can be excluded. For example, 10:00am is 10. When `log time` is excluded, FortiGate uploads all available blackbox logs for the `log date` time.

<!-- page 4510 -->

**To upload black-box logs through SFTP:**

```
# diagnose debug black-box upload sftp <ip address> <user> <password> <destination folder>
<yyyymmdd>
```

**To upload black-box logs through SCP:**

```
# diagnose debug black-box upload scp <destination string> <yyyymmdd>
```

**To export the black-box key:**

```
# diagnose debug black-box get-key
```

### Example

This example shows how you can collect black-box information and provide it to Fortinet Technical Support for decryption and further analysis when you encounter the following issues:

- Occasional high CPU utilization

- Network speed slowdown

- Issues happening at irregular intervals

**To collect black-box information:**

**1.** Ensure the black-box feature is enabled and configured to a preferred interval:.

```
config system global
    set black-box enable
    set black-box-interval 20
end
```

**2.** Check that the black box is running:

```
# diagnose debug black-box info
Black box status: running
Black box recording interval: 20 seconds.
```

When the black box is running, FortiGate records debug logs to its NVMe drive at the regular interval. Logs are encrypted with AES256 encryption. Files are stored in a folder by date and rolled over every hour into a new file. For example, debugs recorded on 2025/04/12 are stored in the `20250412/` folder with log files named:

```
-rw-r--r--
              1 0
                         0
                                 Sat Apr 12 01:00:27 2025
                                                                  5945090 20250412-00.log.gz
-rw-r--r--
              1 0
                         0
                                 Sat Apr 12 02:00:21 2025
                                                                  5905150 20250412-01.log.gz
-rw-r--r--
              1 0
                         0
                                 Sat Apr 12 10:10:08 2025
                                                                  5388410 20250412-02.log.gz
-rw-r--r--
              1 0
                         0
                                 Sat Apr 12 11:00:27 2025
                                                                 13612383 20250412-10.log.gz
-rw-r--r--
              1 0
                         0
                                 Sat Apr 12 12:00:20 2025
                                                                  5894165 20250412-11.log.gz
-rw-r--r--
              1 0
                         0
                                 Sat Apr 12 13:00:14 2025
                                                                  5891399 20250412-12.log.gz
-rw-r--r--
              1 0
                         0
                                 Sat Apr 12 14:00:08 2025
                                                                  5896160 20250412-13.log.gz
-rw-r--r--
              1 0
                         0
                                 Sat Apr 12 15:00:28 2025
                                                                  5940129 20250412-14.log.gz
-rw-r--r--
              1 0
                         0
                                 Sat Apr 12 16:00:22 2025
                                                                  5893402 20250412-15.log.gz
-rw-r--r--
              1 0
                         0
                                 Sat Apr 12 17:00:16 2025
                                                                  5898253 20250412-16.log.gz
...
```

<!-- page 4511 -->
**3.** If an issue occurs, estimate the approximate date and time that the issue occurred, and back up the black-box debug logs to the TFTP server. In this example, the logs for 2025/04/12 10:00 am are backed up to the TFTP server:

```
# diagnose debug black-box upload tftp 192.168.1.58 20250412 10
Uploading file 20250412-10.log.gz...
#############
Send file to tftp server OK.
```

**4.** Generate an encrypted version of the FortiGate symmetric key and provide it to Fortinet Technical Support. Fortinet Technical Support requires the symmetric key to decrypt the debug logs. The symmetric key is protected by the FortiGate's TPM. Technical Support will use an internal tool to decrypt the generated key, which will then be used to decrypt and open the log files.

```
# diagnose debug black-box get-key
    d2gil8gVP1gUYfC8HVgrH5L3Bz0wPhhnsajDeRQ0DL40AY6qPH+b+EmujHPxVjSu
    7cllGnGykCQQCkibvG9yU/3py6BedUqFGygJMhFHZ6jTpzlgkwgUoO/a/MhW9GP1
    Ph3s9PTB0+73lJMMdacwWzoVa4/DgeR5aGdzZFUGYzLCZezh4PixD8rREPVO5Alm
    +zo3W3ImZVhflIG2hCHJZWhDPGNdM+2PZSkMKd7O/VS7m8xTY3W9tTvF8kV9pPUK
    OozzUWSEGw3zZYtEW/kfRSKJi2grE2F79mG2FKWVsqAGJ5z9sjmKM+Q/p4si6H7S
    oYDwJriXP6dPYeXTBhsGGRf8WumDtCVxFGwOy3TV2yI+Mxmxc+X1BkLWEcbEWg5v
    ERa6HAJqBgWOfG0/S2n2juovLyWiVsJ6inKYAdbk0kLENHlkpqvVZ0TrWkv42hzU
    aYYD2DqnnpCYhJ1/Oer/8xZzazY4jxpN/Yw9ks9Ia+ua7dCUosiG50/3N7WHnUW9
    X9A7VbsO+++GyA2xaigDH9+/vqslcT8e9KXeuzaX/mVDev1MNHKqXu+D0jBiGIlK
    /SODP6rEsP9xAXnRx+sE1XEHl1GwTVla8lOInfYk1e6wXGRxn47EcEJw+lYV7dTM
    ksirrzBuMJz5fNsrF3MGrYWo6g4OAGPkxq8JS2CRUHU=
```

## DoS protection

FortiOS includes built-in protection mechanisms in the Node.js–based web service to help secure the administrative GUI from denial-of-service (DoS) attacks. These mechanisms mitigate common attack patterns such as Slowloris and brute-force request flooding, as well as resource exhaustion caused by oversized or excessive login requests. DoS protection is provided through the following components:

- a request monitoring engine

- an HTTP rate-limiting system

- HTTP request size and login queue controls

All components apply to all Node.js web service interfaces, including HTTP, HTTPS, and HTTP/2.

By enforcing request-handling timeouts and limiting excessive connection attempts, and controlling request size and login concurrency, FortiOS improves the resilience of the GUI service, preventing malicious clients from consuming resources and ensuring that administrators can maintain access during periods of high load or attempted attacks.

<!-- page 4512 -->

### HTTP request monitoring

The request monitor tracks all incoming HTTP connections and enforces configurable timeout thresholds for receiving complete HTTP headers and bodies. Connections that do not complete within the configured timeframe are discarded.

This mechanism prevents Slowloris-style attacks, where a client attempts to exhaust server resources by sending headers or body data extremely slowly.

**CLI configuration:**

Use the following commands to configure header and body timeout values:

```
config system global
    set admin-http-request-header-timeout <integer>
    set admin-http-request-body-timeout <integer>
    set admin-http-unauthenticated-request-body-timeout <integer>
end
```

| **Option** | **Description** |
|---|---|
| `admin-http-request-header-` `timeout <integer>` | HTTP request header timeout, in milliseconds (0 will disable the timeout, default = 200). |
| `admin-http-request-body-` `timeout <integer>` | Authenticated HTTP request body timeout, in milliseconds (0 will disable the timeout, default = 1800000). |
| `admin-http-` `unauthenticated-request-` `body-timeout <integer>` | Unauthenticated HTTP request body timeout, in milliseconds, before authentication (0 will disable the timeout, default = 1000). |

### HTTP rate limiting

The HTTP rate limiter controls how many connections and requests a client IP can send to the GUI over time. Each client receives a token pool that regenerates gradually. Requests consume tokens. If a client exhausts its token pool, further requests are rejected until tokens recover. Rate-limiting applies to both authenticated and unauthenticated clients but can be configured to exempt authenticated administrators.

This mechanism helps control brute-force behavior and reduces the load caused by automated attacks.

**CLI configuration:**

Use the following commands to configure rate limiting and exemption:

```
config system global
    set admin-http-rate-limit-max-requests <integer>
    set admin-http-rate-limit-exempt-auth {enable | disable}
end
```

<!-- page 4513 -->
| **Option** | **Description** |
|---|---|
| `admin-http-rate-limit-max-` `requests <integer>` | Maximum number of HTTP requests that are allowed to be made in a second by a single client (0 will disable the rate limiting, default = 100). |
| `admin-http-rate-limit-` `exempt-auth {enable \|` `disable}` | Enable/disable exemption of authenticated administrator sessions from rate limiting. (default = disable). |

### HTTP request size and login protection

To prevent resource exhaustion, FortiOS enforces limits on HTTP request body sizes and the number of pending login requests. Large or slow login requests can delay authentication processing and degrade GUI responsiveness. These controls mitigate DoS scenarios targeting the management plane.

```
config system global
    set admin-http-login-request-size-limit <integer>
    set admin-http-json-request-limit <integer>
    set gui-login-request-rate-limit <integer>
end
```

| **Option** | **Description** |
|---|---|
| `admin-http-login-request-` `size-limit <integer>` | HTTP login request body size limit (1024-32768 bytes, default = 4096). |
| `admin-http-json-request-` `limit <integer>` | HTTP JSON request body size limit (33554432-268435456 bytes, default = 33554432, 0 disables the limit). |
| `gui-login-request-rate-limit` `<integer>` | Maximum number of pending GUI login requests (0-30, default = 0, disabled). |

These settings:

- Prevent oversized request payloads from consuming memory.

- Limit concurrent login processing to protect the authentication daemon.

- Reduce impact of brute force or automated login flooding.

### Troubleshooting

FortiOS provides several diagnostic commands to inspect request monitor and rate limiter status.

**View Node.js HTTP service status:**

Displays status, configured timeouts, and rate limiter tokens.

```
#
   diagnose web-svc server http state
Service: Request Monitor
   status
                       : enabled
   lastMonitored
                       : Wed, 18 Mar 2026 16:55:11 GMT
   headerTimeout
                       : 200ms
   bodyTimeout
                       : 1800000ms
   unauthBodyTimeout
                       : 1000ms
Service: HTTP Rate Limiter
   status
                       : enabled
   lastMonitored
                       : Wed, 18 Mar 2026 16:55:11 GMT
   maxTokens
                       : 5000
   exemptAuthed
                       : disabled
```

<!-- page 4514 -->
**View active HTTP connections:**

Displays the list of currently active HTTP requests and their associated timeout information. Requests are removed from the list automatically when they either time out or complete successfully. This command is available only to super_admin users.

```
#
   diagnose web-svc server http client-connection
IP | Type | Creation | Timeout
   172.19.43.22 | 0 | Wed, 18 Mar 2026 16:55:11 GMT | Wed, 18 Mar 2026 16:55:11 GMT
```

**View HTTP rate limiter token state:**

Displays the list of tracked client IP addresses along with their token levels and current rate-limiter status. Clients that have full tokens and no violations are automatically removed from the list. This command is available only to super_admin users.

```
# diagnose web-svc server http rate-limit details
 IP
                      | Tokens | Blocked | Bursting | Violations | Last Refill
 172.16.200.254
                      | 5000
                               | NO
                                         | NO
                                                   | 0
                                                                | Wed, 18 Mar 2026 16:55:41 GMT
```

**Clear rate limiter state:**

Clears the specified IP address from the rate-limiter database, resetting all rate-limit state for that client. If no IP address is provided, the command clears the entire rate-limiter database.

```
# diagnose web-svc server http rate-limit clear <ip>
```

## Fortinet Security Module and Application Domain Mandatory Access Control

Application Domain Mandatory Access Control (AppDomain MAC) is a kernel-level security mechanism in FortiOS that binds every application or daemon to an application domain.

An application domain groups processes with similar trust levels and security requirements. When a process is assigned to a domain, the system enforces a predefined, fine-grained policy that limits the operating system resources that the process can access.

<!-- page 4515 -->

The Fortinet Security Module (FortiSM) is the enforcement engine that implements AppDomain MAC on FortiOS platforms. It turns the abstract AppDomain MAC concept into a concrete, kernel-level enforcement point. Its core features are:

| **Function** | **Description** |
|---|---|
| Policy Engine | Parses the JSON policy files, creates internal data structures, and evaluates every system call against the domain’s allowed actions. |
| Fine-Grained Enforcement | Intercepts low-level operations (file I/O, socket creation/management, memory protection calls, CMDB accesses, and others) and decides, based on the current domain, whether to permit or deny the request. |
| Capability Control | Maintains a per-process capability list. Any attempt to use a disallowed capability triggers an audit event and is blocked. |
| Logging & Auditing | Generates detailed logs for every violation using the `forti-secure-module` event subtype (visible in the CLI and GUI). |
| Domain Transition Management | Monitors process attribute changes, such as privilege escalation, and prevents crossing into unauthorized domains. Violations are blocked and logged. |

### MAC policies

MAC policies have the following capabilities:

| **Resource** | **Controlled actions** |
|---|---|
| CMDB tables | Read / write permissions for configuration data. |
| File system | Full file-operation control: read, write, exec, mkdir, rmdir, unlink, execve, link, rename, symlink, mount, mknod, chmod. |
| Capability management | Rights granted to each process, such as CAP_CHOWN and CAP_NET_RAW. |
| Socket control | Management of IPv4/IPv6 and Unix sockets for TCP / UDP communications. |
| Domain transition enforcement | Guarantees that a process stays within its intended domain. Any unauthorized transition is blocked. |

The policy itself is in a JSON-formatted configuration file that defines explicit allow/deny rules for each resource type per domain.

<!-- page 4516 -->

### CLI diagnostic commands

### diagnose fortinet-secure-module

| **Sub-command** | **Purpose** |
|---|---|
| `domain list` | Shows the current grouping of domains, the associated daemon PID, and the executable path for each domain. |
| `policy-dump <id>` | Dumps the pre-defined MAC policy for a specific application domain (example shown in Sections 5 & 6). |
| `debug <flag> <value>` | Sets or resets debug logging for a given domain, or globally. |
| `reset` | Disables all FortiSM related debug logging. |

### diagnose fortinet-secure-module domain list

Shows which processes belong to which domain, their PID and binary path.

```
# diagnose fortinet-secure-module domain list
            Domain
                            PID
                                   path:
                INIT-0
                               1
                                  /bin/initXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
             CMDBSVR-6
                            2165
                                  /bin/cmdbsvr
                MISC-4
                             179
                                  /bin/zebos_launcher
                MISC-4
                             188
                                  /bin/uploadd
                MISC-4
                             191
                                  /bin/ipmc_sensord
                MISC-4
                             192
                                  /bin/kmiglogd
          ALL_ACCESS-34
                             193
                                  /bin/httpsd
          ALL_ACCESS-34
                             194
                                  /bin/http_authd
             CONSOLE-1
                             195
                                  /bin/getty
           IPSHELPER-27
                             196
                                  /bin/ipsmonitor
...
```

### diagnose fortinet-secure-module domain policy-dump

Shows the pre-defined MAC policies for a given domain, including:

- Allowed executable locations

- Capability requirements

- CMDB write access (full/read/write).

- ACL types

**Examples**

- Domain ID 3 (CMDBSVR)

```
# diagnose fortinet-secure-module domain policy-dump 3
App Domain CMDBSVR: id=3, mode=global(enforce)
    Allow executable in: anon-mem heap stack file-mod
    Found executable in: anon-mem
    regain-root: allow
cap allow: all
cap required: CAP_CHOWN
cap required: CAP_DAC_OVERRIDE
...
cmdb write access: full access.
acl_type=immutable, denied_num=0, last exclude.
acl_type=read, denied_num=0, last include.
...
```

<!-- page 4517 -->
- Domain ID 4 (MISC)

```
# diagnose fortinet-secure-module domain policy-dump 4
App Domain MISC: id=4, mode=global(enforce)
    Allow executable in: anon-mem heap stack file-mod
    Found executable in: file-mod
    regain-root: allow
cap allow: all
...
cmdb write access: full access.
```

### Debug logs

| **Command** | **Effect** |
|---|---|
| `diagnose fortinet-secure-module debug` `<domain_id> <0-3>` | Sets the debug flag for a specific domain (0 = disabled, 1 = warning only, 2 = notice, 3 = info). |
| `diagnose fortinet-secure-module debug` `reset` | Disables all FortiSM debug logging. |

**Examples**

- Disable debugging for domain MISC (ID 4):

```
# diagnose fortinet-secure-module domain debug 4 0
Debug of Application Domain-MISC with ID 4 is disabled
```

- Enable warning-level debugging for domain MISC (ID 4):

```
# diagnose fortinet-secure-module domain debug 4 1
Debug of Application Domain-GUI with ID 4 is 1
```

- Enable full info-level debugging for domain MISC (ID 4):

```
# diagnose fortinet-secure-module domain debug 4 3
Debug of Application Domain-GUI with ID 4 is 3
```

When debug is enabled, the module logs detailed audit information such as:

<!-- page 4518 -->

```
id=0 f=fortism_audit_log l=267 dmn=MISC pid=209 msg="no match api=open_w() acl=write
path1=/dev/console"
...
id=0 f=fortism_path_permission l=74 dmn=MISC pid=209 msg="checking op=open_w
path=/dev/console, target=(null)"
...
id=0 f=fortism_check_result l=773 dmn=MISC pid=209 msg="allowed api=open_w() acl=write
path1=/dev/console"
```

## MACsec support for FortiGate Rugged Models with hardware switch

MACsec support is added across all applicable FortiGate Rugged (FGR) models with hardware switch. This enables secure Layer-2 encryption and meets mandatory compliance requirements for regulated OT environments where MACsec is required.

**1.** Enable MACsec:

```
# diagnose debug macsec set wan1 0x1234 0x4321 1 2
```

**2.** Examine the configured MACsec:

```
# diagnose debug macsec get wan1
Interface
                         wan1
MACsec enabled
                         1
macsec->encrypt_key
                         0x00000000000000000000000000001234
macsec->decrypt_key
                         0x00000000000000000000000000004321
macsec->sci
                         0x0000000000000001
macsec->ingress_sci
                         0x0000000000000002
```

**3.** Disable MACsec:

```
# diagnose debug macsec clear wan1
```

**4.** Verify that MACsec is disabled:

```
# diagnose debug macsec get wan1
Interface
                        wan1
MACsec enabled
                        0
macsec->encrypt_key
                         0x00000000000000000000000000000000
macsec->decrypt_key
                         0x00000000000000000000000000000000
macsec->sci
                         0x0000000000000000
macsec->ingress_sci
                         0x0000000000000000
```

## Post-Quantum Cryptography in FortiOS

FortiOS supports post-quantum cryptography (PQC) for TLS connections by using quantum-resistant algorithms to encrypt traffic so that it remains protected against future quantum computers.

<!-- page 4519 -->

FortiOS uses OpenSSL 3.5, which provides the NIST-standardized PQC primitives ML-KEM, ML-DSA, and SLH-DSA. OpenSSL 3.5 changes TLS 1.3 defaults so hybrid post-quantum key exchange can happen without configuration changes. Hybrid key exchange combines classical and post-quantum algorithms. The session remains protected as long as at least one component holds.

### Where PQC is used

### HTTPS management

FortiGate can use PQC for HTTPS management sessions automatically when the client also supports it. No CLI option is required to select TLS groups for the admin GUI. See HTTPS management and post-quantum TLS algorithms on page 4286.

### Agentless VPN

Agentless VPN supports PQC for TLS connections. You can select TLS groups under `config vpn ssl settings` with `set tls-groups`. See Post-Quantum Cryptography for Agentless VPN on page 3917.

### SSL/SSH inspection

SSL deep inspection supports hybrid PQC key exchange and post-quantum TLS authentication in supported inspection modes. See Post-Quantum Cryptography support in SSL deep inspection on page 3095.

### IPsec VPN

IPsec VPN supports post-quantum cryptography for IKEv2 key exchange. Hybrid key exchange adds one or more post-quantum key encapsulation mechanisms (KEMs) to the IKE SA establishment in addition to classical algorithms. FortiGate also supports post-quantum signature authentication for VPN peers and can retrieve keying material from an external quantum key distribution (QKD) system. See Post-Quantum Cryptography for IPsec key exchange on page 3213, Post-Quantum readiness on page 3210, Applying hybrid QKD and PQC in IPsec key establishment on page 3226, and IPsec key retrieval with a QKD system on page 3220.

### Authentication servers

Authentication servers that use TLS can control PQC for the connection with `pqc-policy`.

For LDAP, RADIUS, RADSEC, and related `user` entries, set `pqc-policy` to `enable` or `disable`. The default is `enable`. The setting is hidden when the transport does not use TLS.

TLS 1.3 Client Hello offers `X25519MLKEM768` alongside `x25519` when this is enabled.

See Configuring an LDAP server on page 3949 and Configuring a RADSEC client on page 4007.

### Certificates and signatures

OpenSSL 3.5 makes PQC signature algorithms available. TLS certificate migration to PQC signatures is separate from key-exchange migration. Key exchange can negotiate hybrid PQC automatically. Certificate and signature changes depend on the feature and the certificates in use.

<!-- page 4520 -->

## FortiOS memory protection: ASLR, KASLR, PIE, and RELRO

FortiOS hardens its runtime memory layout with a layered set of build-time and load-time protections that together raise the difficulty of exploiting memory-corruption vulnerabilities such as buffer overflows. Two scopes of randomization are applied: userspace processes and the kernel itself. FortiOS 7.4.8 introduced userspace Address Space Layout Randomization (ASLR) together with Position Independent Executable (PIE) compilation and Read-Only Relocations (RELRO). FortiOS 7.6.5 and FortiOS 8.0.0 extend the same defense-in-depth principle to the kernel with Kernel Address Space Layout Randomization (KASLR). FortiOS 8.0.1 adds fine-grained ASLR on vulnerable userspace components.

In userspace, ASLR randomizes the memory locations of a process's key components, such as the stack, heap, and loaded libraries, each time the process starts, so an attacker cannot reliably predict where specific code or data resides. PIE extends that benefit to the main executable itself: without PIE, a binary loads at the same fixed memory address every time, giving an attacker a stable target even when ASLR is active elsewhere. FortiOS binaries are compiled to be relocatable so the executable loads at a random base address on every execution. RELRO protects the Global Offset Table (GOT), an internal structure used to resolve calls to external functions. Without RELRO, the GOT is writable at runtime and could be altered to redirect program execution.

Fine-grained ASLR randomizes the internal code layout within selected binaries so that a single leaked address cannot be used to infer the relative locations of the binary's instructions. It is primarily aimed at hardening sensitive system components against return-oriented programming (ROP) attacks, where an attacker reuses small instruction sequences already present in memory to chain together an exploit. Return-oriented programming is an exploit technique that stitches together existing code snippets, known as gadgets, rather than injecting new code. Fine-grained ASLR shuffles the code sections of these binaries so that the order of gadgets cannot be predicted from one address leak. FortiOS 8.0.1 applies fine-grained ASLR on both x86 and ARM platforms.

KASLR is the kernel-level counterpart to userspace ASLR. The kernel is a single, shared, privileged entity running underneath all userspace processes. Even if every userspace process is fully ASLR-protected, a kernel that always loads at the same known address remains a reliable target for an attacker who gains a foothold. KASLR randomizes where the Linux kernel image and kernel modules are placed in memory at boot time, so the addresses of kernel functions and structures vary each time the system starts. This makes techniques that depend on knowing the address of a specific kernel function or structure, such as privilege-escalation exploits that overwrite a kernel function pointer or credential structure, significantly harder and less reliable. The kernel address is randomized once for each boot and stays fixed for that boot cycle, then changes on the next reboot.

Together, these mechanisms are part of FortiOS's defense-in-depth approach to reducing the impact of memory-corruption vulnerabilities, complementing other protections such as stack canaries. Each closes off a different technique an attacker would otherwise use, so that each time a process starts—and each time the system boots—its code, heap, stack, and kernel base reside at different addresses. A successful exploit against one process or one boot cycle does not reveal addresses reusable against another process or the next restart.

| **Mechanism** | **Scope** | **Protects** | **Effect** |
|---|---|---|---|
| ASLR | Userspace (per process) | Stack, heap, shared libraries | Randomizes memory locations at runtime |
| PIE | Userspace (main executable) | Main executable | Extends ASLR coverage to the binary's own code |
| **Mechanism** | **Scope** | **Protects** | **Effect** |
| RELRO | Userspace (process) | GOT (function call table) | Prevents runtime tampering with resolved functions |
| KASLR | Kernel | Kernel base address and module load addresses | Randomizes the kernel's location at boot |
| Fine-grained ASLR | Userspace (selected components) | Internal code layout of selected binaries | Makes ROP gadget locations unpredictable |

<!-- page 4521 -->

All five mechanisms—ASLR, KASLR, PIE, RELRO, and fine-grained ASLR—are build-time and load-time hardening features. They are enabled automatically based on the platform's RAM capacity (userspace) or platform model (kernel).

### Userspace ASLR, PIE, and RELRO: RAM-based enablement tiers

Userspace ASLR and PIE are enabled on a tiered basis determined by the amount of RAM on the FortiGate model. Fine-grained ASLR provides additional randomization for the internal code layout of specifically hardened components on top of the tiered ASLR coverage.

| **RAM capacity** | **ASLR level** | **What is randomized** |
|---|---|---|
| 8 GB or more | Full ASLR | All processes (with noted exceptions) receive a random load address. |
| 4 GB to 8 GB | Partial ASLR | `/bin/init` is loaded at a random address, but child processes share the load address of init (with noted exceptions) |
| Less than 4 GB (2 GB models) | Not enabled | Excluded due to memory constraints. |

Exceptions: the following daemons do not receive a randomized address:

- cmdbsvr

- smit

- fortilinkd

- ipsengine

Low-end platforms with 8 GB of RAM (notably several soc5-based models) are included in the full ASLR tier because they have as much RAM as some mid-range platforms.

### httpsd ASLR handling

To provide ASLR protection for httpsd, FortiOS now terminates the entire httpsd process group (parent and all children) when a child process crashes. On restart, the new httpsd process is assigned a fresh random address space. This ensures that an attacker cannot rely on a fixed httpsd address across crash and restart cycles.

<!-- page 4522 -->

### KASLR: platform-based enablement

KASLR is enabled automatically on a defined set of VM and hardware models. It is a kernel build-time feature. No CLI command enables or disables it.

- FortiGate-VM platforms running FortiOS 7.6.5 and FortiOS 8.0.0. The supported VM models include FortiGate-VM64-AZURE, VM64-HV, VM64-Xen, VM64-KVM, VM64-ALI, VM64-AWS, VM64-GCP, and FortiGate-ARM64-AZURE.

- Specific NPI (new product introduction) hardware models: FortiGate-3800G, 2500G, 3000G, 3500G, and 400G.

### Scope and limitations

- **Fine-grained ASLR is targeted, not universal.** It protects the internal code layout of selected hardened components rather than every binary in FortiOS, and it is intended to defeat ROP chain attacks by making gadget locations unpredictable.

- **Fine-grained ASLR platform support is limited.** On x86 platforms, it is enabled on mid-range and high-end models, which map to at least the 100F-series and above in FortiOS 8.0. On ARM devices, it is enabled on all platforms with PIE init enabled.

- **Userspace ASLR is RAM-tiered.** 2 GB models are excluded due to memory constraints; 4–8 GB models receive partial ASLR; 8 GB+ models receive full ASLR. The four daemons listed in this topic are exempt from randomization in all tiers.

- **KASLR requires a boot-time entropy source on ARM64 VMs.** On ARM64 (AArch64) VM instances, KASLR needs a source of randomness at boot time to randomize the kernel address. This is sourced automatically on cloud platforms such as Azure and AWS, so no additional configuration is needed. On self-managed KVM/libvirt hosts, you must explicitly pass an entropy source to the VM — add `--rng /dev/urandom` to your `virt-install` command so the host's `/dev/urandom` device is exposed to the guest VM as a virtio-rng device. Without this option, the boot console displays `EFI_RNG_PROTOCOL unavailable, no randomness` `supplied` and KASLR does not randomize the kernel address.

- **KASLR increases kernel image size.** Enabling KASLR increases the kernel image size (averaging about 10%), which is a consideration for low-end models and contributes to the restricted platform set.

- **Memory monitoring recommended (userspace ASLR).** On 4 GB models that run heavy UTM features, about 6–8% memory increase may contribute to conserve-mode conditions. Monitor memory with `diagnose` `sys top` or `get system performance-status`.

- **Crashlogs (userspace ASLR).** Backtrace addresses in crashlogs are now calculated relative to the object file they belong to.
