import { ApiClient, TokenManager, TokenStorage } from "@superjumbo/core";
import { defaultHeaders } from "redux-rest-resource";

const TOKEN_STORAGE_KEY = "api-token";

class LocalStorageTokenStorage implements TokenStorage {
  public getToken(): string | undefined {
    const value = window.localStorage.getItem(TOKEN_STORAGE_KEY);
    return value === null || value === "" ? undefined : value;
  }

  public setToken(token: string | undefined): void {
    if (token === undefined || token === "") {
      this.clearToken();
      return;
    }
    window.localStorage.setItem(TOKEN_STORAGE_KEY, token);
  }

  public clearToken(): void {
    window.localStorage.removeItem(TOKEN_STORAGE_KEY);
  }
}

const syncReduxRestHeaders = (token: string | undefined) => {
  const authValue = token ? `Token ${token}` : "";
  Object.assign(defaultHeaders, {
    ...defaultHeaders,
    Authorization: authValue,
  });
};

const tokenManager = new TokenManager({
  onTokenChange: syncReduxRestHeaders,
  storage: new LocalStorageTokenStorage(),
});

syncReduxRestHeaders(tokenManager.getToken());

const apiClient = new ApiClient({
  tokenManager,
});

export const getAuthHeaders = () => {
  const token = tokenManager.getToken();
  return {
    Authorization: token ? `Token ${token}` : "",
  };
};

export const postAsPromise = async <TData = any, TResult = any>(
  endpoint: string,
  data: TData
): Promise<TResult | undefined> => {
  return apiClient.postJson<TData, TResult>(endpoint, data);
};

export const fetchWithHeaders = (
  endpoint: string,
  options: RequestInit = {}
) => {
  return apiClient.fetch(endpoint, options);
};

export { tokenManager };
