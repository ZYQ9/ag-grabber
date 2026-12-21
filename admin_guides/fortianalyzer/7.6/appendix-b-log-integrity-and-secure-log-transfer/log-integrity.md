---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Appendix B - Log Integrity and Secure Log Transfer"
title: "Log Integrity"
pages: [647, 648]
---

# Log Integrity

<!-- page 647 -->

FortiAnalyzer can create an MD5 checksum for each log file in order to secure logs from being modified after they have been sent to an analytics platform.

The log integrity setting selected determines the values recorded at the time of transmission or when rolling the log:

- **MD5**: Record the log file's MD5 hash value only.

- **MD5-auth**: Record the log file's MD5 hash value and authentication code.

- **None**: Do not record the log file checksum (default).

## Configuring log integrity settings

**To configure FortiAnalyzer log integrity:**

**1.** In the FortiAnalyzer CLI, enter the following commands:

```
configure system global
   set log-checksum {md5 | md5-auth | none}
end
```

## Verifying log-integrity

When log integrity settings are applied, you can view the MD5 checksum for logs in FortiAnalyzer event logs and the FortiAnalyzer CLI.

**To view the log file's MD5 checksum in event logs:**

**1.** Go to *Incidents & Events > Event Monitor > All Events* and select an event log. **2.** In the toolbar, select *Display Raw* to view the raw log details. The MD5 checksum is included in the details of the raw log.

<!-- page 648 -->

```
id=6906469110439837696 itime=2020-12-18 06:47:59 euid=1 epid=1 dsteuid=1 dstepid=1 log_
      id=0031040026 subtype=logfile type=event level=information time=06:47:59 date=2020-12-18
      user=system action=roll msg=Rolled log file tlog.1608270213.log of device
      FGVM01TM20000000 [FGVM01TM20000000] vdom root, MD5 checksum:
      ad85f8e889a3436d75b22b4a33c492ec userfrom=system desc=Rolling disk log file
      devid=FAZVMSTM20000000 devname=FAZVMSTM20000000 dtime=2020-12-18 06:47:59 itime_
      t=1608270479
```

**To query the log file's MD5 checksum in the CLI:**

**1.** Enter the following command in the FortiAnalyzer CLI:

```
execute log-integrity <device_name> <vdom name> <log_name>
```

For example:

```
execute log-integrity FGVM01TM20000000 root tlog.1608279204.log.gz
   Integrity checking passed:
   MD5 checksum is [82598ec0086319db73bd0f9de2396047]
```
