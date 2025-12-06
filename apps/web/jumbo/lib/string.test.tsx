import { getDisplayName } from "./string";

describe("string-utils", () => {
  describe("getDisplayName", () => {
    test("empty string", () => {
      expect(getDisplayName("")).toEqual("");
    });

    test("capitalizes simple words", () => {
      expect(getDisplayName("foobar")).toEqual("Foobar");
    });

    test("camelCase", () => {
      expect(getDisplayName("fooBar")).toEqual("Foo bar");
    });

    test("snake_case", () => {
      expect(getDisplayName("foo_bar")).toEqual("Foo bar");
    });

    test("dash-case", () => {
      expect(getDisplayName("foo-bar")).toEqual("Foo bar");
    });
  });
});
