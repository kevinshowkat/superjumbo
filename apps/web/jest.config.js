module.exports = {
  snapshotSerializers: ["enzyme-to-json/serializer"],
  setupFiles: ["./jumbo/testing/setupTests.ts"],
  transform: { "^.+\\.tsx?$": "ts-jest" },
  moduleDirectories: ["node_modules", "./"],
  collectCoverage: true,
  collectCoverageFrom: ["jumbo/**/*.ts", "jumbo/**/*.tsx"],
  moduleNameMapper: {
    "\\.(jpg|jpeg|png|gif|eot|otf|webp|svg|ttf|woff|woff2|mp4|webm|wav|mp3|m4a|aac|oga)$":
      "<rootDir>/__mocks__/fileMock.js",
    "\\.(css|less)$": "identity-obj-proxy",
    "^@superjumbo/core(.*)$": "<rootDir>/packages/core/src$1"
  }
};
