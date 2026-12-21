---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Getting started"
title: "Product registration with FortiCare"
pages: [122, 129]
---

# Product registration with FortiCare

<!-- page 122 -->

It is recommended to register your product with Fortinet. A FortiCare/FortiCloud account with Fortinet Technical Support (https://support.fortinet.com) is required to register products. This section describes how to register the product and includes information about other tasks performed with a FortiCare/FortiCloud account.

- FortiCare and FortiGate Cloud login on page 122

- FortiCare Register button on page 125

- Transfer a device to another FortiCloud account on page 126

- Deregistering a FortiGate on page 128

## FortiCare and FortiGate Cloud login

With FortiCloud, FortiOS supports a unified login to FortiCare and FortiGate Cloud. The FortiGate Cloud setup is a subset of the FortiCare setup.

- If the FortiGate is not registered, activating FortiGate Cloud will force you to register with FortiCare.

- If a FortiGate is registered in FortiCare using a FortiCloud account, then only that FortiCloud account can be used to activate FortiGate Cloud.

- If a different FortiCloud account was already used to activate FortiGate Cloud, then a notification asking you to migrate to FortiCloud is shown in the GUI after upgrading FortiOS.

The CLI can be used to activate FortiGate Cloud without registration, or with a different FortiCloud account.

**To activate FortiGate Cloud and register with FortiCare at the same time:**

**1.** Go to *Dashboard > Status*. **2.** In the FortiGate Cloud widget, click *Not Activated > Activate*. You must register with FortiCare before activating FortiGate Cloud.

<!-- page 123 -->

**3.** Enter your FortiCare *Email* address and *Password*. **4.** Select your *Country/Region*, *Reseller*, and *End-user type*. **5.** Enable *Sign in to FortiGate Cloud using the same account*. **6.** Click *OK*.

**To activate FortiGate Cloud from System Settings:**

**1.** Go to *System > Settings > Access*. **2.** Under *Single Sign-On* and beside *FortiGate Cloud central management*, click *Activate*.

**3.** Click *Apply*.

**To activate FortiGate Cloud from Fabric connectors:**

**1.** Go to *Security Fabric > Fabric Connectors*. **2.** Click *Central Management*. **3.** Set *Status* to *Enabled*, and set *Type* to FortiGate Cloud. *FortiGate Cloud*.

**4.** Click *OK*.

**To activate FortiGate Cloud on an already registered FortiGate:**

**1.** Go to *Dashboard > Status*. **2.** In the *FortiGate Cloud* widget, click *Not Activated > Activate*.

**3.** Enter the password for the account that was used to register the FortiGate.

<!-- page 124 -->

**4.** Click *OK*. The *FortiGate Cloud* widget now shows the activated FortiCloud account.

**To migrate from the activated FortiGate Cloud account to the registered FortiCloud account:**

**1.** Go to *System > FortiGuard*. **2.** Go to the *Subscriptions > Licensed* tab. **3.** In the *Support* widget, click *Transfer FortiGate to another account*.

**4.** Enter the *Password* of the current FortiCloud account.

**5.** Enter the target *FortiCloud Account* name and *Password*, then click *Next*. **6.** Review the information in the *From* and *To* fields, then click *Transfer*.

<!-- page 125 -->

**To activate FortiGate Cloud using an account that is not used for registration:**

**1.** Enter the following with the credentials for the account being used to activate FortiGate Cloud:

```
# execute fortiguard-log login <account_id> <password>
```

**2.** Check the account type:

```
# diagnose fdsm contract-controller-update
Protocol=2.0|Response=202|Firmware=FAZ-4K-FW-2.50-
100|SerialNumber=FAMS000000000000|Persistent=false|ResponseItem=HomeServer:172.16.95.151:443*A
lterServer:172.16.95.151:443*Contract:20200408*NextRequest:86400*UploadConfig:False*Management
Mode:Local*ManagementID:737941253*AccountType:multitenancy
Result=Success
```

A FortiCloud account that is not used for the support portal account cannot be used to register FortiGate. Attempting to activate FortiGate Cloud with this type of account will fail.

For FortiGates managed by FortiGate Cloud, automatic firmware patch may be enabled depending on the FortiGate Cloud version and portal in use. See the Administration Guide for the applicable FortiGate Cloud version and portal:

- Standard Portal Administration Guide

- 25.1.a Portal (Beta) Administration Guide

- Premium Portal Administration Guide

## FortiCare Register button

The FortiCare *Register* button is displayed in the GUI on various Fabric and device related pages and widgets.

- To access the *Register* button on a topology page, click on or hover over the FortiGate device:

- To access the button from the *System > Firmware & Registration* or *System > HA* page, right-click on the device name.

<!-- page 126 -->

The *Register* button is also accessible from tooltips for devices on the *Managed FortiAPs* and *Managed FortiSwitches pages*.

Clicking *Register* opens the *Device Registration* pane. If a device is already registered, the pane still opens and displays the device information.

Primary and secondary HA members can be registered to FortiCare at the same time from the primary unit by using the *Register* button. The secondary unit will register through the HA proxy.

In this example, a HA member is registered from the *Physical Topology* page.

**To register a HA member to FortiCare:**

**1.** On the primary unit, go to *Security Fabric > Physical Topology*, or expand the *Security Fabric* widget on the *Status* dashboard. **2.** Hover over the HA member and click *Register*. The *Device Registration* pane opens. **3.** Select the device and click *Register*. **4.** Enter the required FortiCloud account information (password, country or region, reseller) and click *Submit*. **5.** Once the registration is complete, click *Close*.

## Transfer a device to another FortiCloud account

Master account users can transfer a device from one FortiCloud/FortiCare account to another. Users can transfer a device up to three times within a twelve-month time period. If more transfers are required within the twelve-month time period, contact Technical Support to request the transfer.

### Requirements:

To transfer an account, you must:

- Have access to the FortiGate, as well as both the FortiCloud and FortiCare accounts.

- Be a master account user. To verify if you are the master account user, log in to support.fortinet.com. Click the username, then select *My Account*.

<!-- page 127 -->

The *Account Profile* page opens.

**To transfer an account in the GUI:**

**1.** Go to *Dashboard > Status*. **2.** In the *Licenses* widget, click the *Support* link, then click *Transfer FortiGate to Another Account*.

You can also transfer an account from *System > FortiGuard*.

**3.** In the *Current FortiCloud Account* fields, enter the username and password for the current account. In the *Target FortiCloud Account* fields, enter the new username and password. **4.** Click *Next*.

<!-- page 128 -->

**5.** Review the information, then click *Transfer*.

After the transfer is complete, the new the FortiCloud account is displayed in the *Licenses* widget.

## Deregistering a FortiGate

An administrator can deregister a FortiGate if the device has been registered for three or more years, using the GUI or CLI, without having to contact FortiCare administration. After the device is deregistered, all associated contracts are also deregistered, and all of the administrator's information is wiped.

**To deregister the FortiGate in the GUI:**

**1.** Go to *System > FortiGuard* and in the *FortiCare Support* row select *Actions > Deregister FortiGate*. The FortiCare Deregistration pane opens. **2.** Enter your password then click *Next*. **3.** Confirm the FortiGate deregistration then click *Submit*. If the FortiGate has been registered for less then three years, the deregistration will fail.

<!-- page 129 -->

**To deregister the FortiGate in the CLI:**

```
# diagnose forticare direct-registration product-deregister <accountID> <password>
```

If the FortiGate has been registered for less then three years, the deregistration will fail:

```
forticare_product_deregister:1335: Failed to get response (rc = 0, http_code = 403)
Unit deregistration unsuccessful.
```
