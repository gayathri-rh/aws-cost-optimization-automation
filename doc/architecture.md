# Architecture

## High-Level Architecture

```mermaid
flowchart TD
  EB[EventBridge Schedule\nDaily/Manual Trigger] --> L[AWS Lambda (Python 3.10)\nEBS Snapshot Cleanup]
  L --> EC2API[AWS EC2 API (boto3)\nDescribeSnapshots / DescribeInstances / DescribeVolumes / DeleteSnapshot]
  EC2API --> SNAP[(EBS Snapshots\nOwner=self)]
  EC2API --> INST[(EC2 Instances\nFilter: running)]
  EC2API --> VOL[(EBS Volumes\nAttachments check)]
  L --> CW[CloudWatch Logs\nprint() output]
