---
product: "FortiSwitchOS"
version: "7.6.7"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9c663509-50a3-11f1-a33a-02356ffb40d9/FortiSwitchOS-7.6.7-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/7.6.7/fortiswitchos-administration-guide"
chapter: "Whatʼs new in FortiSwitchOS 7.6.7"
title: "Whatʼs new in FortiSwitchOS 7.6.7"
pages: [10, 11]
---

# Whatʼs new in FortiSwitchOS 7.6.7

<!-- page 10 -->

Release 7.6.7 provides the following new features:

- The `set speed auto-module` command has been changed to `set speed detect-by-module` (under `config` `switch physical-port`). For more details, see Detect-by-module speed detection on page 143.

- After the password of an admin is changed, all sessions being used by that admin are automatically closed. Previously, the admin could continue using active sessions after the admin’s password was changed. For more information about administrator passwords, see Setting the administrator password on page 73.

- On the Switch > Interfaces page, the icon now indicates that `auto-network` is enabled on the switch. When the icon is blue, it indicates an active inter-switch link (ISL) trunk. Previously, the icon indicated that FortiLink discovery was enabled. For more information about `auto-network`, see Configuring auto-topology on page 385.

<!-- page 11 -->
