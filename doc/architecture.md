```mermaid
flowchart TD
  EB[EventBridge Schedule\nDaily or Manual Trigger] --> L[AWS Lambda\nPython 3.10\nEBS Snapshot Cleanup]

  L --> EC2API[AWS EC2 API via boto3\nDescribeSnapshots\nDescribeInstances\nDescribeVolumes\nDeleteSnapshot]

  EC2API --> SNAP[EBS Snapshots\nOwner self]
  EC2API --> INST[EC2 Instances\nFilter running]
  EC2API --> VOL[EBS Volumes\nAttachments check]

  L --> CW[CloudWatch Logs\nprint output]
