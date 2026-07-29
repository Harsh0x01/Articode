import React from "react";

const TEMPLATES = [
  { id: "README", label: "README", description: "Project overview and setup guide" },
  { id: "RFC", label: "RFC", description: "Technical proposal for review" },
  { id: "DesignDoc", label: "Design Doc", description: "Architecture and design specification" },
  { id: "APIDoc", label: "API Doc", description: "API endpoint documentation" },
];

interface TemplatePickerProps {
  onSelect: (templateId: string) => void;
}

export default function TemplatePicker({ onSelect }: TemplatePickerProps) {
  return (
    <div>
      <h3 style={{ fontSize: "14px", color: "#888", marginBottom: "12px" }}>Insert Template</h3>
      <div style={{ display: "flex", flexDirection: "column", gap: "8px" }}>
        {TEMPLATES.map((t) => (
          <button
            key={t.id}
            onClick={() => onSelect(t.id)}
            style={{
              background: "#1a1a2e",
              color: "#eee",
              border: "1px solid #333",
              borderRadius: "8px",
              padding: "12px",
              textAlign: "left",
              cursor: "pointer",
              display: "flex",
              flexDirection: "column",
              gap: "4px",
            }}
          >
            <span style={{ fontWeight: 600, color: "#12D6E8" }}>{t.label}</span>
            <span style={{ fontSize: "12px", color: "#888" }}>{t.description}</span>
          </button>
        ))}
      </div>
    </div>
  );
}
