```mermaid
flowchart TD
    A["EventBridge<br/>Scheduled Daily / Manual Trigger"]
    B["AWS Lambda<br/>Python 3.10<br/>EBS Snapshot Cleanup Function"]
    C["Snapshot Filtering Logic<br/>Retention Policy: 30 days<br/>Tag Protection: DoNotDelete<br/>Dry Run Validation"]
    D["AWS EC2 API via boto3<br/>DescribeSnapshots<br/>DescribeInstances<br/>DescribeVolumes<br/>DeleteSnapshot"]
    E["EBS Snapshots<br/>Owner = self"]
    F["EC2 Instances<br/>Filter: Running"]
    G["EBS Volumes<br/>Attachment Check"]
    H["CloudWatch Logs<br/>Execution Output"]

    A --> B
    B --> C
    C --> D
    D --> E
    D --> F
    D --> G
    B --> H
