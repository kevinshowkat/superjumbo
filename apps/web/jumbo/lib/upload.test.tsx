import { uploadIfNecessary } from "./upload";

describe("upload", () => {
  beforeEach(() => {
    fetchMock.resetMocks();
  });
  describe("uploadIfNecessary", () => {
    test("returns a URL without uploading", async () => {
      const url = "http://example.com";
      const result = await uploadIfNecessary(url);
      expect(result).toEqual(url);
    });

    test("uploads via fetch", async () => {
      const url = "http://new-url.com";
      fetchMock.mockResponseOnce(JSON.stringify({ data: url }));
      const result = await uploadIfNecessary(new File([], "test.png"));
      expect(result).toEqual(url);
    });
  });
});
