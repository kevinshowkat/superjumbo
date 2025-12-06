export interface TokenStorage {
  getToken(): string | undefined;
  setToken(token: string | undefined): void;
  clearToken(): void;
}

export class MemoryTokenStorage implements TokenStorage {
  private token: string | undefined;

  public getToken(): string | undefined {
    return this.token;
  }

  public setToken(token: string | undefined): void {
    this.token = token ?? undefined;
  }

  public clearToken(): void {
    this.token = undefined;
  }
}
