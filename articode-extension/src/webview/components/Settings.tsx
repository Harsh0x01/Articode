import React from "react";

interface ConfigEntry {
  key: string;
  value: string;
}

export default function Settings() {
  const [config, setConfig] = React.useState<ConfigEntry[]>([]);

  React.useEffect(() => {
    const handler = (event: MessageEvent) => {
      const msg = event.data;
      if (msg.command === "configData") {
        setConfig(msg.data);
      }
    };
    window.addEventListener("message", handler);

    const vscode = (window as any).acquireVsCodeApi?.();
    if (vscode) {
      vscode.postMessage({ command: "getConfig" });
    }

    return () => window.removeEventListener("message", handler);
  }, []);

  const handleOpenSettings = () => {
    const vscode = (window as any).acquireVsCodeApi?.();
    if (vscode) {
      vscode.postMessage({ command: "openSettings" });
    }
  };

  return (
    <div>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: "16px" }}>
        <h3 style={{ fontSize: "14px", color: "#888", margin: 0 }}>Extension Settings</h3>
        <button
          onClick={handleOpenSettings}
          style={{
            background: "#12D6E8",
            color: "#000",
            border: "none",
            borderRadius: "4px",
            padding: "6px 12px",
            fontSize: "12px",
            cursor: "pointer",
          }}
        >
          Open VS Code Settings
        </button>
      </div>
      {config.length === 0 ? (
        <p style={{ color: "#888", fontSize: "13px" }}>
          Loading configuration...
        </p>
      ) : (
        <div style={{ display: "flex", flexDirection: "column", gap: "6px" }}>
          {config.map((entry) => (
            <div
              key={entry.key}
              style={{
                background: "#1a1a2e",
                borderRadius: "6px",
                padding: "10px 12px",
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
              }}
            >
              <span style={{ fontSize: "13px", color: "#ccc" }}>{entry.key}</span>
              <span style={{ fontSize: "12px", color: "#888", fontFamily: "monospace" }}>
                {entry.value}
              </span>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
