---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "SIEM Collector"
title: "SIEM Collector in the FortiAnalyzer CLI"
pages: [544, 549]
---

# SIEM Collector in the FortiAnalyzer CLI

<!-- page 544 -->

## CLI configuration

The SIEM Collector be configured using the following command:

```
config system soc collector
```

This command allows collector registration from CLI terminal, along with an option to configure the log-queue limits and log-level for each process. For more information, see the FortiAnalyzer CLI Reference.

```
FAZVM64-202 # config system soc collector
(collector)# tree
-- <collector> -- status
               |- verify-ssl
               |- name
               |- super-addr
               |- super-port
               |- org-name
               |- client-id
               |- client-secret
               |- perf-mode
               |- <log-queue> -- win-queue-size-limit-mb
                              |- win-queue-file-count-limit
                              |- linux-queue-size-limit-mb
                              |- linux-queue-file-count-limit
                              |- config-queue-size-limit-mb
                              |- config-queue-file-count-limit
                              |- logs-queue-size-limit-mb
                              +- logs-queue-file-count-limit
               +- <log-level> -- all
                              |- phMonitor
                              |- phParser
                              |- phAgentManager
                              |- phDiscover
                              |- phEventPackager
                              |- phPerfMonitor
                              |- phEventForwarder
                              +- phEventHandler
```

Sample configuration:

```
config system soc collector
        config log-level
            set all info
            set phAgentManager info
            set phDiscover info
            set phEventForwarder info
            set phEventHandler info
            set phEventPackager info
            set phMonitor info
            set phParser info
            set phPerfMonitor info
        end
        config log-queue
            set config-queue-size-limit-mb 3000
        end
    set status enable
    set client-id "<client-id>"
    set client-secret "<client-secret>"
    set name "202"
    set org-name "Super"
    set super-addr "xxx.xxx.xxx.xxx"
end
```

<!-- page 545 -->
### Performance mode

The performance mode controls the amount of system resources allocated to the SIEM Collector.

By default, `perf-mode` is set to `balanced`. It can be configured as:

```
(collector)# set perf-mode
 minimum
               Restrict system resources for the SIEM collector.
 balanced
               Moderate resource usage for balanced performance of the SIEM collector.
 aggressive
               Allow more system resources for peak performance of the SIEM collector.
```

## Diagnose commands

The following command provides debugging and health information for the SIEM Collector:

```
FAZVM64-202 # diagnose soc collector
 debug
           SIEM collector debug status
 health
           SIEM-Collector health information
```

For debug, you can show config and logs:

```
FAZVM64-202 # diagnose soc collector debug
 phoenix-config
                   Show SIEM Collector config.
 phoenix-log
                   Show SIEM Collector log.
 upload
                   Upload SIEM collector messages/logs to FTP or SFTP server.
```

For health, you can retrieve the entire SIEM Collector health metrics.

```
FAZVM64-202 # diagnose soc collector health
SOC Collector health metrics
- hostInfo ......................................... succeeded.
- versionInfo ...................................... succeeded.
- hardware ......................................... succeeded.
- eps .............................................. succeeded.
diskTotal_mb: 9000
- eventUploadQueue ................................. succeeded.
- loadAverage ...................................... succeeded.
- processStat ...................................... succeeded.
- cpuUsage ......................................... succeeded.
- memoryUsage ...................................... succeeded.
- swapUsage ........................................ succeeded.
- diskUsage ........................................ succeeded.
cat: can't open '/opt/phoenix/cache/health/collectorUpgradeRecord.csv': No such file or directory
- upgradeStat ...................................... succeeded.
- vipStatus ........................................ succeeded.
currentTime : 1787683837
nodeType : Collector
healthSummary :
        summary : Normal
        reason :
                attribute : CPU Utilization
                value : Normal
                reason : 15min Load average less than 1 times vCPUs. CPU Utilization less than 75%
                attribute : Memory Utilization
                value : Normal
                reason : Memory Utilization less than 85%
                attribute : Swap Space Utilization
                value : Normal
                reason : Swap In Rate less than 7MBps
                attribute : Disk Utilization
                value : Normal
                reason : All Disk Utilization less than 75%
                attribute : I/O Utilization
                value : Normal
                reason : CPU Idle Wait less than 15%
                attribute : Process Health
                value : Normal
                reason : All processes are up more than 22 hour(s). All processes CPU Utilization
less than 50%. All processes memory Utilization less than 50%
                attribute : Event Pipeline
                value : Normal
                reason : Collector Buffer less than 20MB
hostInfo :
        name : FAZVM64-202
        ip : xxx.xxx.xxx.202
        replicationLeader : false
versionInfo :
        version : 7.6.0.0733
        dsVersion : 7.6.0.0733
        commitHash : 76790629eed
        builtOn : 1786317417
hardware :
        vCPU : 4
        memory_gb : 8
eps :
        3min : 1000.51
        15min : 991.74
        30min : 599.17
        internal3min : 0.15
        internal15min : 0.21
        internal30min : 0.16
        perfMon3min : 1.03
        perfMon15min : 1.17
        perfMon30min : 0.70
        allocatedEPS : 70862100.000000
        incomingEPS : 1001
        dropLicenseEPS : 0
        organizationEPS :
                custId : 1
                eps : 991
eventUploadQueue :
        total_mb : 0.000
        total_file : 0
        event_mb : 0.000
        event_file_num : 0
        windows_mb : 0.000
        windows_file_num : 0
        linux_mb : 0.000
        linu_file_num : 0
        svn_mb : 0.000
        svn_file_num : 0
        used_pct : 0.00
        diskTotal_mb : 9000
        lastUploadTime : 1787683833
loadAverage :
        1min : 1.26
        5min : 1.48
        15min : 1.39
processStat :
        processName : phParser
        uptime_sec : 79843
        cpuUtil_pct : 1
        residentMemory_mb : 1082
        memoryUtil_pct : 13.6
        diskRead_kbps : 0.00
        diskWrite_kbps : 0.00
        owner : root
        processName : phAgentManager
        uptime_sec : 79843
        cpuUtil_pct : 0
        residentMemory_mb : 15
        memoryUtil_pct : 0.2
        diskRead_kbps : 0.00
        diskWrite_kbps : 0.00
        owner : root
        processName : phDiscover
        uptime_sec : 79843
        cpuUtil_pct : 0
        residentMemory_mb : 15
        memoryUtil_pct : 0.2
        diskRead_kbps : 0.00
        diskWrite_kbps : 0.00
        owner : root
        processName : phEventPackager
        uptime_sec : 79843
        cpuUtil_pct : 1
        residentMemory_mb : 541
        memoryUtil_pct : 6.8
        diskRead_kbps : 0.00
        diskWrite_kbps : 0.00
        owner : root
        processName : phPerfMonitor
        uptime_sec : 79843
        cpuUtil_pct : 0
        residentMemory_mb : 16
        memoryUtil_pct : 0.2
        diskRead_kbps : 0.00
        diskWrite_kbps : 0.00
        owner : root
        processName : phEventForwarder
        uptime_sec : 79843
        cpuUtil_pct : 0
        residentMemory_mb : 14
        memoryUtil_pct : 0.2
        diskRead_kbps : 0.00
        diskWrite_kbps : 0.00
        owner : root
        processName : phMonitor
        uptime_sec : 79843
        cpuUtil_pct : 1
        residentMemory_mb : 20
        memoryUtil_pct : 0.3
        diskRead_kbps : 0.00
        diskWrite_kbps : 0.00
        owner : root
cpuUsage :
        used_pct : 4.0
        system_pct : 9.6
        user_pct : 12.0
        free_pct : 96.0
        idleWait_pct : 0.3
memoryUsage :
        total_mb : 7970
        used_mb : 6097
        free_mb : 1873
        used_pct : 21.4
swapUsage :
        total_mb : 18432
        used_mb : 6178
        in_bps : 3276.8
        out_bps : 0.0
        used_pct : 33.52
diskUsage :
        filesystem : rootfs
        mountedOn : /
        type : rootfs
        size_mb : 3891.2
        used_mb : 825.5
        avail_mb : 3072.0
        used_pct : 21
        filesystem : /dev/sda1
        mountedOn : /data
        type : ext3
        size_mb : 1945.6
        used_mb : 1228.8
        avail_mb : 769.6
        used_pct : 61
upgradeStat :
        upgradeVersion : N/A
        downloadStatus : N/A
        installStatus : N/A
vipStatus :
        vipActive : false
collectorInfo :
        status : registered
supervisorSummary :
        id : 1
        name : Super
        healthStatus : Normal
        nodes :
                name : 202
                nodeType : Collector
                status : Normal
                reason :
```

<!-- page 549 -->
