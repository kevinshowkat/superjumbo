import { API_ROOT } from "jumbo/lib/constants";
import { postAsPromise, tokenManager } from "jumbo/lib/network";

const login = async (userIdentifier: string, password: string) => {
  const isEmailAddress = userIdentifier.match(/^.*\@.*\.\w{2,3}/);
  const userIdType = isEmailAddress ? "email" : "username";

  return postAsPromise(`${API_ROOT}/auth/login/`, {
    password,
    [userIdType]: userIdentifier,
  }).then(storeApiToken);
};

const logout = async () => {
  clearApiToken();
  return postAsPromise(`${API_ROOT}/auth/logout/`, "");
};

const register = async (
  email: string,
  username: string,
  password1: string,
  password2: string
) => {
  return postAsPromise(`${API_ROOT}/auth/registration/`, {
    email,
    password1,
    password2,
    username,
  }).then(storeApiToken);
};

const storeApiToken = <T extends { key?: string }>(data: T): T => {
  const token = data.key;
  if (token) {
    tokenManager.setToken(token);
  } else {
    tokenManager.clearToken();
  }
  return data;
};

const clearApiToken = () => {
  tokenManager.clearToken();
};

export default {
  login,
  logout,
  postAsPromise,
  register,
};
