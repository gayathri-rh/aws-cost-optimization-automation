```mermaid
flowchart TD
  S[Start] --> A[DescribeSnapshots owner self]
  A --> B[DescribeInstances state running]
  B --> C[For each snapshot]
  C --> D{VolumeId present}
  D -- No --> E[Delete snapshot\nNo volume id]
  D -- Yes --> F[Describe volume]
  F --> G{Attachments exist}
  G -- No --> H[Delete snapshot\nVolume not attached]
  G -- Yes --> I[Keep snapshot]
  F --> J{Volume not found}
  J -- Yes --> K[Delete snapshot\nVolume missing]
  J -- No --> L[Stop and log error]
  E --> C
  H --> C
  I --> C
  K --> C
  C --> Z[End]
