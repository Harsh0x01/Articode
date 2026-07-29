import { SidecarClient } from "../api/client";

export class HealthChecker {
  private client: SidecarClient;
  private interval: ReturnType<typeof setInterval> | null = null;

  constructor(client: SidecarClient) {
    this.client = client;
  }

  start(callback: (healthy: boolean) => void): void {
    this.check(callback);
    this.interval = setInterval(() => this.check(callback), 5000);
  }

  stop(): void {
    if (this.interval) {
      clearInterval(this.interval);
      this.interval = null;
    }
  }

  private async check(callback: (healthy: boolean) => void): Promise<void> {
    try {
      const { status } = await this.client.health();
      callback(status === "ok");
    } catch {
      callback(false);
    }
  }
}
