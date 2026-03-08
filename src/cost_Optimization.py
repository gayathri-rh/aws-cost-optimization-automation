#########################################
# Description: This script identifies and removes unused AWS EBS snapshots to reduce unnecessary cloud storage costs.
#Version: 1.0
#Environment: AWS Lambda / Python 3.10
#Dependencies: boto3
#Author: Gayathri Ravi
########################################

import boto3
from datetime import datetime, timezone

# Configuration
DRY_RUN = True           # Change to False to enable actual deletion
RETENTION_DAYS = 30      # Only delete snapshots older than this
PROTECTED_TAG = "DoNotDelete"

def lambda_handler(event, context):

    ec2 = boto3.client('ec2')
    deleted_count = 0
    skipped_count = 0

    # Get all EBS snapshots owned by the account
    response = ec2.describe_snapshots(OwnerIds=['self'])

    # Get all active EC2 instance IDs
    instances_response = ec2.describe_instances(
        Filters=[{'Name': 'instance-state-name', 'Values': ['running']}]
    )

    active_instance_ids = set()

    for reservation in instances_response['Reservations']:
        for instance in reservation['Instances']:
            active_instance_ids.add(instance['InstanceId'])

    # Iterate through snapshots
    for snapshot in response['Snapshots']:

        snapshot_id = snapshot['SnapshotId']
        volume_id = snapshot.get('VolumeId')

        # -----------------------------
        # Snapshot Age Check
        # -----------------------------
        snapshot_time = snapshot['StartTime']
        age = (datetime.now(timezone.utc) - snapshot_time).days

        if age < RETENTION_DAYS:
            print(f"Skipping snapshot {snapshot_id} (only {age} days old)")
            skipped_count += 1
            continue

        # -----------------------------
        # Tag Protection Check
        # -----------------------------
        tags = snapshot.get('Tags', [])

        protected = any(tag['Key'] == PROTECTED_TAG for tag in tags)

        if protected:
            print(f"Skipping protected snapshot {snapshot_id}")
            skipped_count += 1
            continue

        # -----------------------------
        # Snapshot without volume
        # -----------------------------
        if not volume_id:

            if DRY_RUN:
                print(f"[DRY RUN] Snapshot {snapshot_id} would be deleted (no volume attached)")
            else:
                ec2.delete_snapshot(SnapshotId=snapshot_id)
                print(f"Deleted snapshot {snapshot_id} (no volume attached)")
                deleted_count += 1

        else:
            # -----------------------------
            # Check if volume exists
            # -----------------------------
            try:
                volume_response = ec2.describe_volumes(VolumeIds=[volume_id])

                attachments = volume_response['Volumes'][0]['Attachments']

                if not attachments:

                    if DRY_RUN:
                        print(f"[DRY RUN] Snapshot {snapshot_id} would be deleted (volume not attached)")
                    else:
                        ec2.delete_snapshot(SnapshotId=snapshot_id)
                        print(f"Deleted snapshot {snapshot_id} (volume not attached)")
                        deleted_count += 1

            except ec2.exceptions.ClientError as e:

                if e.response['Error']['Code'] == 'InvalidVolume.NotFound':

                    if DRY_RUN:
                        print(f"[DRY RUN] Snapshot {snapshot_id} would be deleted (volume missing)")
                    else:
                        ec2.delete_snapshot(SnapshotId=snapshot_id)
                        print(f"Deleted snapshot {snapshot_id} (volume missing)")
                        deleted_count += 1

    # -----------------------------
    # Final Cleanup Report
    # -----------------------------
    print("---------- Cleanup-Summary ----------")
    print(f"Snapshots Deleted : {deleted_count}")
    print(f"Snapshots Skipped : {skipped_count}")
    print("-------------------------------------")
