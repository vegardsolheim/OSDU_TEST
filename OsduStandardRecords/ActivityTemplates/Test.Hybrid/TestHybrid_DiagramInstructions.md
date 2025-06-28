# Diagram Generation Instructions

To create the diagram for this ActivityTemplate:

1. **Mermaid Diagram Code:**

```mermaid
graph TD
    %% Input Parameters
    IN1["TestStringInput<br/>(String)"]
    style IN1 fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    IN2[("DataReference<br/>(DataObject)")]
    style IN2 fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    %% Activity Template
    ACTIVITY{"TestHybrid<br/>Activity Template"}
    style ACTIVITY fill:#fff3e0,stroke:#e65100,stroke-width:3px
    %% Output Parameters
    OUT2["TestDefaultString<br/>(String)"]
    style OUT2 fill:#fff8e1,stroke:#e65100,stroke-width:2px
    %% Connections
    IN1 --> ACTIVITY
    IN2 --> ACTIVITY
    ACTIVITY --> OUT1
    ACTIVITY --> OUT2
```

2. **Save Location:**
   - Create directory: `_diagrams/Test.Hybrid/`
   - Save as: `TestHybrid.1.png`
   - Full path: `../_diagrams/Test.Hybrid/TestHybrid.1.png`

3. **Generation Options:**
   - Use Mermaid Live Editor: https://mermaid.live/
   - Use Mermaid CLI: `mmdc -i diagram.mmd -o TestHybrid.1.png`
   - Use VS Code Mermaid extension
   - Use online Mermaid to PNG converters

4. **Diagram Guidelines:**
   - Use consistent colors for parameter types
   - DataObject parameters use cylinder shapes
   - String/Numeric parameters use rectangle shapes
   - Activity Template uses hexagon shape
   - Include parameter types in labels

The diagram should show the flow from input parameters through the ActivityTemplate to output parameters.
