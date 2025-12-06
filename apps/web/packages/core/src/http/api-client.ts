import { TokenManager } from "../auth/token-manager";

type FetchImplementation = typeof fetch;

export interface ApiClientOptions {
  baseUrl?: string;
  fetchImpl?: FetchImplementation;
  tokenManager: TokenManager;
  defaultHeaders?: Record<string, string>;
}

export class ApiClient {
  private readonly baseUrl?: string;
  private readonly fetchImpl: FetchImplementation;
  private readonly tokenManager: TokenManager;
  private readonly defaultHeaders: Record<string, string>;

  constructor(options: ApiClientOptions) {
    const fetchFn = options.fetchImpl ?? globalThis.fetch;
    if (!fetchFn) {
      throw new Error("No fetch implementation available");
    }

    this.fetchImpl = fetchFn.bind(globalThis);
    this.tokenManager = options.tokenManager;
    this.baseUrl = options.baseUrl;
    this.defaultHeaders = options.defaultHeaders ?? {};
  }

  public getAuthHeaders(): Record<string, string> {
    const token = this.tokenManager.getToken();
    return token ? { Authorization: `Token ${token}` } : {};
  }

  public async fetch(
    endpoint: string,
    options: RequestInit = {},
  ): Promise<Response> {
    const url = this.resolveEndpoint(endpoint);
    const authHeaders = this.getAuthHeaders();
    const mergedHeaders = {
      ...this.defaultHeaders,
      ...(options.headers as Record<string, string> | undefined),
      ...authHeaders,
    };

    const requestInit: RequestInit = {
      ...options,
      headers: mergedHeaders,
    };

    return this.fetchImpl(url, requestInit);
  }

  public async postJson<TData = unknown, TResult = unknown>(
    endpoint: string,
    data: TData,
  ): Promise<TResult | undefined> {
    const response = await this.fetch(endpoint, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(data),
    });

    if (response.status === 204) {
      return undefined;
    }

    const responseBody = await response.json();
    if (response.status >= 400) {
      throw responseBody;
    }

    return responseBody;
  }

  public clearToken(): void {
    this.tokenManager.clearToken();
  }

  public setToken(token: string | undefined): void {
    this.tokenManager.setToken(token);
  }

  private resolveEndpoint(endpoint: string): string {
    if (!this.baseUrl || /^https?:\/\//.test(endpoint)) {
      return endpoint;
    }

    const needsSlash = !endpoint.startsWith("/");
    const normalizedBase = this.baseUrl.endsWith("/")
      ? this.baseUrl.slice(0, -1)
      : this.baseUrl;

    return `${normalizedBase}/${needsSlash ? endpoint : endpoint.slice(1)}`;
  }
}
