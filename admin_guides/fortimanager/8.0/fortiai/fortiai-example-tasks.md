---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiAI"
title: "FortiAI example tasks"
pages: [993, 1034]
---

# FortiAI example tasks

<!-- page 993 -->

The following are some example tasks that can be performed using the FortiAI assistant:

Performing IoT device analysis using FortiAI - Example on page 993

- 

Creating scripts using FortiAI - Example on page 999

- 

Configure site-to-site VPN using FortiAI - Example on page 1001

- 

- Checking and diagnosing the VPN tunnel using FortiAI - Example on page 1005

- SD-WAN overlay configuration using FortiAI - Example on page 1010 Add new devices to existing VPN networks using FortiAI - Example on page 1018

- 

- Diagnose, troubleshoot, and remediate slow access to cloud or on-premise servers and applications -Example on page 1026

## Performing IoT device analysis using FortiAI - Example

**1.** Ask FortiAI to tell you what you need to do in order to detect IoT devices for FortiGates.

- The FortiAI assistant will provide you with a list of prerequisites that must be met for IoT device detection.

<!-- page 994 -->

**2.** Ask FortiAI to help you perform the prerequisite checks on your FortiGates.

- The FortiAI assistant provides you with a widget where you can select devices on which to perform the prerequisite check. You can select devices or device groups, and click *Confirm* to perform the prerequisite check.

<!-- page 995 -->

- Once the check is completed, the FortiAI assistant will display the results of the check.

**3.** Ask FortiAI to provide you with more IoT information on your FortiGates.

- The FortiAI assistant provides a widget to get the IoT device status from your FortiGates. You can select one or more FortiGates and click Confirm to proceed with the task. IoT device data is displayed for the selected FortiGates.

<!-- page 996 -->

**4.** Ask the FortiAI assistant to generate a pie chart based on the results.

- The FortiAI assistant will generate a pie chart graph based on the IoT device data collected from the previous prompt.

<!-- page 997 -->

**5.** Ask the FortiAI assistant to generate a report based on the data.

- The FortiAI assistant generates a report based on the data and the report is downloaded.

**6.** Ask the FortiAI assistant to quarantine the device with MAC address 80:81:82:83:84:85 on FortiGate-AI-1.

- The FortiAI assistant will ask you to confirm the quarantine of the specified device. Click *Confirm* to quarantine the device.

<!-- page 998 -->

<!-- page 999 -->

- You can confirm the device was quarantined on the FortiGate.

## Creating scripts using FortiAI - Example

**1.** Ask FortiAI to help create a firewall address of `10.2.2.1` and `awesome-service.com`.

- The FortiAI agent creates a script that creates two firewall addresses: one for the IP *10.2.2.1* and one for the FQDN *awesome-service.com*.

<!-- page 1000 -->

- Click *Copy Code* to save the code to your clipboard.

- Click *Save Script* to edit the generated response as a new script, with the script name and comments automatically created. The script is saved to Device Manager > Scripts.

- Click *Save CLI Template* to save the generated script to *Device Manager > Provisioning* *Templates > CLI Template*.

<!-- page 1001 -->

## Configure site-to-site VPN using FortiAI - Example

**1.** Ask FortiAI to help configure site-to-site VPN. FortiAI will prompt you with two choices in order to understand your network environment.

**a.** Select *upload an image*, and FortiAI will provide a widget where you can upload an image of your topology. The maximum size of this file is 5MB.

<!-- page 1002 -->

**i.** FortiAI will prompt you with a summary of the network that you can review and confirm.

<!-- page 1003 -->

**ii.** FortiAI will generate the script and script explanation.

**iii.** Click *Copy Code* to copy the scripts to the clipboard. **iv.** Select *Save Script* to edit the generated response as a new script, with the script name and comments automatically filled in. The script is saved in *Device Manager > Scripts*. You must manually change your `psksecret` in the script.

<!-- page 1004 -->

**b.** Select *Select Devices*, and FortiAI will provide a widget where you can select the devices, WAN, and LAN interface, as well as actions to add or delete items in the list.

**i.** Click *Confirm* when you have finished selecting your devices. **ii.** FortiAI will generate the script and script explanation.

<!-- page 1005 -->

## Checking and diagnosing the VPN tunnel using FortiAI - Example

**1.** Ask FortiAI to check the VPN tunnel status.

**a.** FortiAI will prompt you to select a device. Click *Confirm*.

<!-- page 1006 -->

**b.** FortiAI reports the status of the tunnel based on the selected device.

**2.** Ask FortiAI to help Diagnose VPN. FortiAI will review the request and determine that it must get the summarized status of all VPN tunnels to identify any that are down using the `get_vpn_summary` command.

**3.** FortiAI will request permission to perform the action using the `get_vpn_summary` command. Accept the request to continue. FortiAI will provide a summarized status to indicate which tunnels are down, and ask you which specific tunnel you want to diagnose.

<!-- page 1007 -->

**4.** Select a device and VPN tunnel name. If the assistant requires more information, it will request you to *Confirm* the devices and VPN tunnels that you want to diagnose. **5.** The FortiAI assistant will perform a series of actions to get the tunnel status. Click *Allow* or *Deny* for each prompt that appears to continue, and FortiAI will attempt to diagnose the issue.

**6.** Example result 1: WAN interface is disabled. In this example, the FortiAI assistant identified from the diagnose results that the WAN interface is disabled. This is a clear error, so FortiAI will attempt to fix the error by creating a script to push an updated configuration to the FortiGate. **a.** Click *Allow* to give permission to the assistant to run the script on the affected device, or copy the script code to use on your own.

<!-- page 1008 -->

**b.** If the assistant is performing the action, it will automatically prompt you with the *Installation Wizard* to install the changes on the target device.

**7.** Example result 2: PSK secret mismatch. In this example, the FortiAI assistant identifies that the configurations appear consistent. Because the PSK secret is encrypted, FortiAI cannot clearly determine whether there is an error with the PSK, and instead

<!-- page 1009 -->

advises the administrator to double check the PSK to ensure there are no typos or mismatches.

<!-- page 1010 -->

## SD-WAN overlay configuration using FortiAI - Example

**1.** Ask the FortiAI assistant to help configure the SD-WAN overlay.

**2.** Provide information about the network, including Hubs and Branches, using a network diagram or descriptive text. In this example, the option to upload a network diagram image is selected by clicking the *Attach* button in the chat and uploading the image.

<!-- page 1011 -->

FortiAI will process the image and provide you with a summary of the network topology information that it extracted from the diagram. FortiAI asks you to confirm that the information is correct.

<!-- page 1012 -->

**3.** Confirm that the information extracted from the network diagram image is correct. FortiAI will process the information and present the configurations that it will use to create the SD-WAN Overlay Template within the chat. **4.** Review the generated SD-WAN Overlay Template provided by FortiAI. You can configure the template in the chat window as needed. Click *Confirm*.

<!-- page 1013 -->

<!-- page 1014 -->

**5.** FortiAI will display the steps that it is taking to prepare and create the SD-WAN Overlay Template.

**6.** After it has finished generating the SD-WAN Overlay Template and related configurations, a full list of the configurations that have been generated are displayed.

<!-- page 1015 -->

<!-- page 1016 -->

**7.** FortiAI will ask you how to proceed. You can ask FortiAI to review the SD-WAN Overlay Configuration.

**8.** Once you have reviewed the SD-WAN Overlay Template, you can ask the FortiAI assistant to install the configurations.

<!-- page 1017 -->

<!-- page 1018 -->

Click *Confirm* for the Hub and Branches configurations to proceed with the installation to those devices.

**9.** After the installation to both the Hub and Branch devices has been completed successfully, you will be presented with a message indicating that the installation was successful and that your network is now configured and ready for use.

## Add new devices to existing VPN networks using FortiAI - Example

You can use FortiAI to add new devices to existing VPN networks.

**Add new device to an existing VPN network:**

**1.** Ask the AI assistant to add a new device to an existing VPN. FortiAI assistant responds by asking you to provide information about the device you want to add to the VPN. **2.** Provide the name of the existing reference device you want to copy the configuration from.

<!-- page 1019 -->

**3.** Select the new device and the WAN/LAN port, and click *Confirm*.

FortiAI will create scripts based on the reference device which you can copy or save.

<!-- page 1020 -->

**4.** Click *Save Script*, review the script, and click *OK*.

<!-- page 1021 -->

**5.** Run the script.

<!-- page 1022 -->

**6.** Install the policy package to push the script's configuration to the FortiGate.

**Add new device to existing VPN network with IPsec VPN communities:**

**1.** In this example, the FortiManager has one IPsec VPN Community configured called *Dialup_GW*.

<!-- page 1023 -->

**2.** Ask the AI assistant to add a new device to an existing VPN.

**3.** Select the new device and choose teh WAN/LAN port, and click *Confirm*.

**4.** FortiAI will detect that the source device is a member of VPN communities. Confirm the VPN community information.

<!-- page 1024 -->

**5.** Click *Confirm*, and FortiAI will add the new device to the existing VPN created by VPN communities.

**Add new device to existing VPN network with IPsec Tunnel Template:**

**1.** Ask the AI assistant to add a new device to an existing VPN. The FortiAI assistant will ask you to confirm the details of the device.

<!-- page 1025 -->

**2.** Select the new device and the WAN/LAN port, and click *Confirm*. FortiAI assistant detects the existing templates, template groups, and device groups that should be joined for onboarding, and asks you to confirm to join the IPsec template.

**3.** Click *Confirm*, and FortiAI will assign the templates, template groups, and device groups. The device is added to the existing VPN.

<!-- page 1026 -->

## Diagnose, troubleshoot, and remediate slow access to cloud or on-premise serv...

FortiAI can diagnose, troubleshoot, and remediate slow access to cloud or on-premise servers and applications.

- Example 1: Network is slow from IP 10.1.1.10 to Salesforce application on page 1027

- Example 2: Network slow between IP 10.1.1.10 to YouTube on page 1028

- Example 3: Network slow between IP 10.1.1.10 to 10.1.2.10 on page 1030

- Example 4: Network slow between IP 10.1.1.10 and cloud server 172.20.1.10 on page 1032

<!-- page 1027 -->

### Example 1: Network is slow from IP 10.1.1.10 to Salesforce application

**To use FortiAI to diagnose traffic between a user and Salesforce:**

**1.** FortiAI can be asked to diagnose slow network traffic between a user's IP and applications like Salesforce. **2.** FortiAI lists the diagnostic steps that it will follow in order to determine necessary information about the request. For example, when diagnosing slow network to Salesforce from an internal IP address:

- FortiAI will determine the destination IP address for Salesforce using the SD-WAN internet services app list.

- FortiAI will check if there is an active SD-WAN session between the source and destination IP address.

- FortiAI will prompt the user to select the SD-WAN session for further diagnosis.

**3.** Once the SD-WAN session is confirmed, FortiAI will continue to diagnose the issue.

<!-- page 1028 -->

**4.** After the issue has been diagnosed, FortiAI will provide the administrator with its observations, recommendations, and a summary.

### Example 2: Network slow between IP 10.1.1.10 to YouTube

**1.** FortiAI can be asked to diagnose slow network traffic between a user's IP and applications like YouTube.

<!-- page 1029 -->

**2.** FortiAI lists the diagnostic steps that it will follow in order to determine necessary information about the request. For example, when diagnosing slow network to YouTube from an internal IP address:

- FortiAI will determine the destination IP address for YouTube using the SD-WAN internet services app list.

- FortiAI will check if there is an active SD-WAN session between the source and destination IP address.

- FortiAI will prompt the user to select the SD-WAN session for further diagnosis.

**3.** Once the SD-WAN session is confirmed, FortiAI will continue to diagnose the issue.

<!-- page 1030 -->

**4.** After the issue has been diagnosed, FortiAI will provide the administrator with its observations and recommendations. A summary of the diagnosis results is provided to the administrator.

### Example 3: Network slow between IP 10.1.1.10 to 10.1.2.10

**1.** FortiAI can be asked to diagnose slow network traffic between a user's IP and internal IPs like 10.1.2.10.

<!-- page 1031 -->

**2.** FortiAI lists the diagnostic steps that it will follow in order to determine necessary information about the request. For example, when diagnosing slow network to an internal IP address from an internal IP address:

- FortiAI will check if there is an active SD-WAN session between the source and destination IP address.

- FortiAI will prompt the user to select the SD-WAN session for further diagnosis.

**3.** Once the SD-WAN session is confirmed, FortiAI will continue to diagnose the issue.

<!-- page 1032 -->

**4.** After the issue has been diagnosed, FortiAI will provide the administrator with its observations and recommendations. A summary of the diagnosis results is provided to the administrator.

### Example 4: Network slow between IP 10.1.1.10 and cloud server 172.20.1.10

**1.** FortiAI can be asked to diagnose slow network traffic between a user's IP and cloud servers (e.g. IP 172.20.1.10).

**2.** FortiAI lists the diagnostic steps that it will follow in order to determine necessary information about the request. For example, when diagnosing slow network to a cloud server from an internal IP address:

- FortiAI will check if there is an active SD-WAN session between the source and destination IP address.

- FortiAI will prompt the user to select the SD-WAN session for further diagnosis.

<!-- page 1033 -->

**3.** Once the SD-WAN session is confirmed, FortiAI will continue to diagnose the issue.

**4.** After the issue has been diagnosed, FortiAI will provide the administrator with its observations and recommendations. A summary of the diagnosis results is provided to the administrator.

<!-- page 1034 -->
