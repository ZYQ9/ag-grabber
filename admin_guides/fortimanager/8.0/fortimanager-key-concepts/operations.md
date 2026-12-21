---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiManager Key Concepts"
title: "Operations"
pages: [56, 65]
---

# Operations

<!-- page 56 -->

This section describes how the different FortiManager operations use the device layer and the ADOM and policy layer to configure FortiGates.

This section describes the following FortiManager operations:

- Install policy package on page 57

- Install device settings only on page 57

- Quick install (device db) on page 57

- Re-install policy on page 58

- Import configuration on page 58

- Retrieve configuration on page 59

- Auto-update and auto-retrieve on page 59

<!-- page 57 -->

- Auto-backup on page 59

- Refresh on page 60

- Revert on page 60

- Sequence of operations for installation to managed devices on page 60

## Install device settings only

The *Install Wizard* includes access to the *Install Device Settings (only)* operation. The *Install Device Settings* *(only)* operation pushes the device configuration from FortiManager device layer to a FortiGate device.

Before you initiate the installation, you can access an installation preview. If you do not want to install the changes, you can cancel the operation without modifying anything.

FortiManager compares the configuration information that it has with the current configuration on the FortiGate. It then pushes the necessary configuration changes to the FortiGate to ensure that the FortiGate is synchronized with FortiManager.

The install operation can include only device settings or device settings and policy packages. When policy packages are included, the policies defined in the policy package are inserted into the device database, where they overwrite any related settings existing in the device database.

For more information, see Install device settings only on page 203.

## Quick install (device db)

The *Quick Install (Device DB)* operation pushes device configuration from the FortiManager device layer to a FortiGate device. This operation does not have an installation preview, and you cannot cancel this operation.

The quick install operation is useful for zero-touch provisioning or when you are familiar with the changes you are applying.

## Install policy package

If you do not have a policy package assigned to your FortiGate(s), the best way to install a policy package for the first time is by using the *Install Wizard* and the *Install Policy Package & Device Settings* operation. This operation takes ADOM and policy layer information (from the *Policies & Objects* module) and installs the settings to the device layer, and the difference from the device layer is installed to the FortiGate(s).

You can access an installation preview for this operation. If you do not want to install the changes, you can cancel the operation without modifying anything.

See Installing policy packages and device settings on page 200.

<!-- page 58 -->

### FGFM recovery

When FortiManager installs policy packages to a FortiGate, the FortiGate will restart the FGFM tunnel after each installation and attempt to reconnect to FortiManager.

When the `rollback-allow-reboot` command is enabled on FortiManager and the reconnection fails, the FortiGate will reboot to recover the previous configuration from its config file and attempt to reestablish the connection with FortiManager. You can enable or disable the reboot recovery using the following FortiManager CLI command. This option is disabled by default.

```
config system dm
  set rollback-allow-reboot {enable |disable}
end
```

For more information, see FGFM Recovery Logic in the Communications Protocol Guide.

## Re-install policy

If you have already a policy package assigned to your FortiGate(s), you can use the *Re-install Policy* operation. This operation takes ADOM and policy layer information (from the *Policies & Objects* module) and installs it to the device layer and to FortiGate(s). You can access an installation preview for this operation. If you do not want to install the changes, you can cancel the operation without modifying anything.

Using the re-install feature, administrators may install multiple policy packages from a single workflow, reducing the need for separate installation actions and helping ensure consistent policy deployment across managed devices.

For more information, see Reinstall a policy package on page 435.

## Import configuration

The *Import Configuration* operation copies policies and policy-related objects from the device layer into the ADOM and policy layer, creating a policy package that reflects the current configuration of the FortiGate device. The import operation does not modify the FortiGate configuration.

The imported objects go into the shared object database.

If you are importing an object that already exists in the object database (same object type and name), you have the following choices:

**1.** Update the definition for the object in the database. When you update the definition for an object in the database, it affects all FortiGates that reference the object. All FortiGates that reference the object go out of sync, and the updated object is considered a pending change. This action is equivalent to manually updating an object. **2.** Keep the definition for the object that is already in the database. When you keep the definition for an object in the database, all FortiGates that reference the object remain synchronized. The next time that you install to the FortiGate, the definition for the object from the FortiManager database is pushed to the device.

<!-- page 59 -->

After you import policies and objects from FortiGate to FortiManager, you might see some objects deleted the first time that you install a policy package to the FortiGate. The objects are on FortiGate because the objects are unused. FortiManager does not need to keep unused objects. You can always install the objects back to the FortiGate by adding them to a policy rule.

For more information, see Importing policies and objects from managed devices on page 195.

## Retrieve configuration

The retrieve operation retrieves the FortiGate configuration and stores it in the device database on FortiManager.

The policy package is not updated when you retrieve a FortiGate configuration.

If you make a change locally on the FortiGate, and then retrieve the FortiGate configuration, the change is stored in the database. However, if a policy also includes the same setting, the setting from the policy overwrites the setting on the FortiGate the next time that the policy package is installed.

For more information, see Viewing configuration revision history on page 244.

## Auto-update and auto-retrieve

The auto-retrieve operation is only invoked if the FortiGate fails to initiate an auto-update operation. When FortiManager detects a change on the FortiGate, it automatically retrieves the full configuration.

The auto-update operation is enabled by default. To disable auto-update and allow the administrator to accept or refuse updates, use the following CLI commands:

```
config system admin setting
    set auto-update disable
end
```

When a change is made on the FortiGate, but the change is not initiated by a FortiManager install operation, the FortiGate automatically sends the configuration changes to FortiManager. If the change from FortiGate is a device level setting, the policy layer status in FortiManager remains unchanged. If the change from FortiGate is a policy level setting, the policy layer status in FortiManager might change to *Conflict status*. It is highly recommended to always modify settings on FortiManager and not on FortiGate.

## Auto-backup

The auto-backup operation is similar to auto-update, but only available when the FortiManager is in backup mode. The FortiGate device will wait until the FortiGate admin user has logged out before performing the backup.

For more information, see ADOM modes on page 1194.

<!-- page 60 -->

## Refresh

FortiManager queries FortiGate to update that FortiGate's current synchronization status. For more information, see Refreshing a device on page 178.

## Revert

The revert operation loads a saved configuration revision into the device database. The revert operation does not affect the policy package or other modules. As a result, you may need to update the policy package to ensure that the policy package is aligned with the device database.

After the revert operation completes, complete the following actions to install the changes to the FortiGate:

**1.** Import the configuration from the managed FortiGate to synchronize the policy package stored in the ADOM database. **2.** Re-install the policy package from FortiManager.

For more information, see Viewing configuration revision history on page 244.

## Sequence of operations for installation to managed devices

When FortiManager installs changes to managed devices, for example installing Policy Packages and CLI templates to a FortiGate, it follows a sequence where the configuration is first copied to the device's *Device* *Database* on FortiManager before actual installation to the target device.

This section includes the following:

- FortiManager databases used during installation on page 60

- Sequence for installing changes to managed devices on page 61

- Execution sequence for real devices on page 62

- Execution sequence for model devices on page 62

- Installation example on page 63

### FortiManager databases used during installation

The FortiManager has two databases that are used in the process of installing configuration changes to target devices.

- **ADOM Database**: The FortiManager's ADOM Database includes all ADOM objects including policy objects, provisioning templates, AP Profiles, FortiSwitch templates, and FortiExtender templates.

- **Device (FortiGate) Database**: The FortiManager's Device (FortiGate) Database has complete configuration files for each FortiGate that is managed by the FortiManager.

The diagram below demonstrates the relationship between the *ADOM Database*, *Device Database* and *target* *device* (real FortiGate) when installing changes.

<!-- page 61 -->

### Sequence for installing changes to managed devices

The process of installing the changes to the target FortiGate is as follows:

**1.** FortiManager copies the ADOM objects (including policy objects, Provisioning Templates, etc.) related to the configuration change from the *ADOM Database* to the *Device Database* for the target FortiGate. This is also called the VDOM copy operation.

- As an example, each command line in a CLI template is applied to the configuration file stored in the *Device Database* for the target FortiGate.

- At this point, the configuration file in the *Device Database* is an updated and completely new version.

- See Execution sequence for real devices on page 62 and Execution sequence for model devices on page 62 for the exact sequence of operations. **2.** FortiManager retrieves the current configuration file from the real FortiGate device and compares it to the newly updated configuration file in the *Device Database* to determine the difference (diff) between the old and new configuration. FortiManager installs the changes identified in the diff to the target device.

The diff between the old and new configuration is installed to the target FortiGate, but *not* the original content. Because of this behavior, some object details (for example, some command lines in a CLI template) are not directly pushed to the target FortiGate. Instead, FortiManager is responsible to make sure that the changes identified in the diff are correctly updated on the real FortiGate.

<!-- page 62 -->

### Execution sequence for real devices

The templates, packages, and profiles are applied to the *Device Database* from the *ADOM Database* in the following order:

**1.** System template. **2.** CLI template (Pre-VDOM Copy). **3.** Threat weight template. **4.** IPsec tunnel template. **5.** Static route template. **6.** BGP template. **7.** NSX-T service template. **8.** SD-WAN template. **9.** AP Profile. **10.** FortiSwitch template. **11.** FortiExtender template. **12.** Policy Package. **13.** CLI template (Post-VDOM Copy).

When installing the changes to a real FortiGate:

- FortiManager compares the *Device Database* of the target FortiGate with the configuration retrieved from the real FortiGate device.

- FortiManager generates a diff of the configuration.

- FortiManager installs the difference on the real FortiGate.

### Execution sequence for model devices

Pre-Run CLI/Jinja templates run once on a model device to preconfigure them with required settings, for example to add interfaces to a FortiGate-VM. Pre-run CLI/Jinja templates are exclusively available to model devices, and can only be assigned to model devices.

Similar to other Provisioning Templates, the pre-run CLI/Jinja template is only applied to the *Device Database* on the FortiManager side, not to the target FortiGate.

When a pre-run CLI template has been assigned to a model device, it will be automatically applied to the model device's *Device Database* once the *Add Device* wizard completes. Once applied, the pre-run CLI template is unassigned from the model device.

The templates, packages, and profiles are applied to the *Device Database* from the *ADOM Database* in the following order:

**1.** Pre-run CLI template (Only available on model devices. Pre-run CLI/Jinja templates are applied to the *Device Database* once the *Add Device* wizard completes). **2.** System template. **3.** CLI template (Pre-VDOM Copy). **4.** Threat weight template. **5.** IPsec tunnel template. **6.** Static route template. **7.** BGP template.

<!-- page 63 -->

**8.** NSX-T service template. **9.** SD-WAN template. **10.** AP Profile. **11.** FortiSwitch template. **12.** FortiExtender template. **13.** Policy Package. **14.** CLI template (Post-VDOM Copy).

With zero touch provisioning, you only need to assign Provisioning Templates and Policy Packages to model devices and are not required to perform any of the installation actions (see the note below for best practices and exceptions). Once the real device comes online, FortiManager copies everything to the *Device Database* (excluding the pre-run CLI template which is automatically applied when the model device is added to FortiManager) and then installs it on the real device as part of the auto-link process.

- When a model device has a Policy Package assigned, it is recommended as a best practice that you perform the Policy Package installation before bringing the real device online so that you can catch potential configuration errors before auto-link occurs.

- When a model device is part of a device group, and the device group itself is the installation target of a Policy Package, the policy will *not* be installed automatically during the auto-link process. You *must* perform a Policy Package install before bringing the real device online.

### Installation example

The following example demonstrates that during installation to a real FortiGate device, FortiManager does not push the content of a CLI template to the FortiGate line-by-line. Instead FortiManager identifies the difference between the *Device Database* and the FortiGate's current configuration, and is responsible for installing the necessary changes.

**1.** On the FortiManager, a CLI template is assigned to a FortiGate-60E. The CLI template contains the following commands:

```
config firewall policy
   delete 1
end
config firewall policy
   edit "1"
      set action accept
      set srcintf "internal1"
      set dstintf "internal1"
      set srcaddr "all"
      set dstaddr "all"
      set schedule "always"
      set service "ALL"
      set logtraffic all
   next
end
```

**2.** The real FortiGate-60E is currently configured with *Policy ID 1* as shown below:

```
config firewall policy
   edit 1
      set uuid bddc84d8-a64f-51ed-405b-90156f074f85
      set srcintf "any"
      set dstintf "any"
      set action accept
      set srcaddr "all"
      set dstaddr "all"
      set schedule "always"
      set service "ALL"
      set logtraffic all
   next
end
```

<!-- page 64 -->
**3.** To install the updated Policy Package to the FortiGate-60E, FortiManager first copies all of the CLI template's content from the FortiManager's *ADOM Database* to the *Device Database* for the FortiGate-60E.

```
config firewall policy
   delete 1
end
config firewall policy
   edit "1"
      set action accept
      set srcintf "internal1"
      set dstintf "internal1"
      set srcaddr "all"
      set dstaddr "all"
      set schedule "always"
      set service "ALL"
      set logtraffic all
   next
end
```

**4.** After the copy process is finished, the FortiGate-60E's device configuration status on FortiManager is shown as *Modified*. **5.** FortiManager compares the modified FortiGate-60E's *Device Database* with the real FortiGate-60E's configuration, and generates a diff of the configuration. The changes identified in the diff are pushed to the real FortiGate-60E. In this example, the installation log below shows that only *Policy ID 1's UUID*, *source interface*, and *destination interface* settings are installed on the real FortiGate-60E as those are the differences identified.

```
Starting log (Run on device)
Start installing
   FGT60ETK19025756 $  config firewall policy
   FGT60ETK19025756 (policy) $  edit 1
   FGT60ETK19025756 (1) $  set uuid 2fa87c82-a765-51ed-e337-052557345417
   FGT60ETK19025756 (1) $  set srcintf "internal1"
   FGT60ETK19025756 (1) $  set dstintf "internal1"
   FGT60ETK19025756 (1) $  next
   FGT60ETK19025756 (policy) $  end
---> generating verification report
<--- done generating verification report
install finished
```

<!-- page 65 -->
