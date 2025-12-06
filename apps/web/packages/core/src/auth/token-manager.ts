import { TokenStorage } from "./token-storage";

export type TokenChangeHandler = (token: string | undefined) => void;

export interface TokenManagerOptions {
  storage: TokenStorage;
  onTokenChange?: TokenChangeHandler;
}

export class TokenManager {
  private readonly storage: TokenStorage;
  private readonly onTokenChange?: TokenChangeHandler;

  constructor(options: TokenManagerOptions) {
    this.storage = options.storage;
    this.onTokenChange = options.onTokenChange;
  }

  public getToken(): string | undefined {
    return this.storage.getToken();
  }

  public setToken(token: string | undefined): void {
    if (token === undefined || token === "") {
      this.clearToken();
      return;
    }
    this.storage.setToken(token);
    this.onTokenChange?.(token);
  }

  public clearToken(): void {
    this.storage.clearToken();
    this.onTokenChange?.(undefined);
  }
}
