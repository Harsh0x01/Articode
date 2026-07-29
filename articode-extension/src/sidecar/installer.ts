import * as vscode from "vscode";
import { execSync } from "child_process";
import path from "path";

export class DependencyInstaller {
  private outputChannel: vscode.OutputChannel;

  constructor() {
    this.outputChannel = vscode.window.createOutputChannel("Articode Installer");
  }

  install(serverPath: string): boolean {
    try {
      this.outputChannel.appendLine("Installing Articode Python dependencies...");
      execSync("python -m pip install -r requirements.txt", {
        cwd: serverPath,
        stdio: "pipe",
      });
      this.outputChannel.appendLine("Dependencies installed successfully.");
      return true;
    } catch (err: any) {
      this.outputChannel.appendLine(`Installation failed: ${err.message}`);
      vscode.window.showErrorMessage(
        "Articode: Failed to install Python dependencies. Check output for details.",
      );
      return false;
    }
  }
}
