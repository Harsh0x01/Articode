import React from "react";

interface HealthScoreProps {
  score: number;
}

export default function HealthScore({ score }: HealthScoreProps) {
  const color = score >= 80 ? "#08C6A1" : score >= 50 ? "#ffaa00" : "#ff4444";

  return (
    <div
      style={{
        background: "#1a1a2e",
        borderRadius: "12px",
        padding: "24px",
        minWidth: "200px",
        textAlign: "center",
      }}
    >
      <div style={{ fontSize: "14px", color: "#888", marginBottom: "8px" }}>
        Documentation Health
      </div>
      <div style={{ fontSize: "48px", fontWeight: 700, color }}>
        {score}%
      </div>
      <svg width="120" height="120" viewBox="0 0 120 120" style={{ marginTop: "12px" }}>
        <circle
          cx="60" cy="60" r="52"
          fill="none" stroke="#333" strokeWidth="8"
        />
        <circle
          cx="60" cy="60" r="52"
          fill="none" stroke={color} strokeWidth="8"
          strokeDasharray={`${(score / 100) * 327} 327`}
          strokeLinecap="round"
          transform="rotate(-90 60 60)"
        />
      </svg>
    </div>
  );
}
