import * as vscode from "vscode";
import { ChildProcess, spawn, spawnSync } from "child_process";
import path from "path";

export class SidecarManager {
  private process: ChildProcess | null = null;
  private port: number;
  private outputChannel: vscode.OutputChannel;

  constructor() {
    this.port = vscode.workspace.getConfiguration("articode").get("serverPort", 9124);
    this.outputChannel = vscode.window.createOutputChannel("Articode Sidecar");
  }

  start(): void {
    const serverPath = this.resolveServerPath();
    if (!serverPath) {
      this.outputChannel.appendLine("Articode server not found. Run setup first.");
      return;
    }

    const pythonCmd = this.findPython();

    this.outputChannel.appendLine(`Starting Articode sidecar on port ${this.port}...`);
    this.process = spawn(pythonCmd, ["-m", "uvicorn", "src.main:app", "--host", "127.0.0.1", "--port", String(this.port)], {
      cwd: serverPath,
      stdio: ["pipe", "pipe", "pipe"],
    });

    this.process.stdout?.on("data", (data: Buffer) => {
      this.outputChannel.append(data.toString());
    });

    this.process.stderr?.on("data", (data: Buffer) => {
      this.outputChannel.append(data.toString());
    });

    this.process.on("exit", (code) => {
      this.outputChannel.appendLine(`Sidecar exited with code ${code}`);
      this.process = null;
    });

    this.process.on("error", (err) => {
      this.outputChannel.appendLine(`Failed to start sidecar: ${err.message}`);
    });
  }

  stop(): void {
    if (this.process) {
      this.process.kill();
      this.process = null;
    }
  }

  private resolveServerPath(): string | null {
    const workspaceFolders = vscode.workspace.workspaceFolders;
    if (!workspaceFolders) return null;

    const root = workspaceFolders[0].uri.fsPath;
    const possible = path.join(root, "articode-server");
    return possible;
  }

  private findPython(): string {
    const cmds = ["python3", "python"];
    for (const cmd of cmds) {
      try {
        const result = spawnSync(cmd, ["--version"], { stdio: "pipe" });
        if (result.status === 0) return cmd;
      } catch {
        continue;
      }
    }
    return "python";
  }
}
