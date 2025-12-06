import { configure } from "enzyme";
import Adapter from "enzyme-adapter-react-16";
import { GlobalWithFetchMock } from "jest-fetch-mock";

configure({ adapter: new Adapter() });

// Mock createObjectURL (not supported by JSDom)
if (!window.URL.createObjectURL) {
  const createObjectURL = jest.fn();
  createObjectURL.mockReturnValue("blob://mock-object-url");
  Object.defineProperty(window.URL, "createObjectURL", {
    value: createObjectURL,
  });
}

// Mock fetch.
const customGlobal: GlobalWithFetchMock = global as GlobalWithFetchMock;
// tslint:disable-next-line: no-var-requires
customGlobal.fetch = require("jest-fetch-mock");
customGlobal.fetchMock = customGlobal.fetch;
