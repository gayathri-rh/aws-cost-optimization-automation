```mermaid
flowchart TD
    A["⚡ Lambda Handler Start"] --> B["Fetch Snapshots — OwnerIds: self"]
    B --> C["Fetch Running EC2 Instances"]
    C --> D["🔁 Loop: For Each Snapshot"]

    D --> E{"Age less than 30 days?"}
    E -->|Yes| F["⏭ Skip — Too Recent"]
    E -->|No| G{"Has DoNotDelete Tag?"}

    G -->|Yes| H["⏭ Skip — Protected"]
    G -->|No| I{"Has Volume ID?"}

    I -->|No — Orphan| J{"DRY_RUN enabled?"}
    J -->|Yes| K["📋 Log — Would delete, no volume"]
    J -->|No| L["🗑 Delete — No volume attached"]

    I -->|Yes| M["Call DescribeVolumes API"]
    M --> N{"Volume exists?"}

    N -->|Not Found| O{"DRY_RUN enabled?"}
    O -->|Yes| P["📋 Log — Would delete, volume missing"]
    O -->|No| Q["🗑 Delete — Volume missing"]

    N -->|Found| R{"Has Attachments?"}
    R -->|Yes| S["⏭ Skip — Volume in use"]
    R -->|No| T{"DRY_RUN enabled?"}
    T -->|Yes| U["📋 Log — Would delete, not attached"]
    T -->|No| V["🗑 Delete — Volume not attached"]

    D -->|All snapshots processed| W["📊 Cleanup Summary — Deleted / Skipped counts"]
