const webpack = require("webpack");
const CopyWebpackPlugin = require("copy-webpack-plugin");
const TsconfigPathsPlugin = require("tsconfig-paths-webpack-plugin");
const MiniCssExtractPlugin = require("mini-css-extract-plugin");
const { CleanWebpackPlugin } = require("clean-webpack-plugin");
const path = require("path");

module.exports = {
  entry: {
    main: "./jumbo/index.tsx",
    worker: "./jumbo/worker.tsx",
  },
  output: {
    path: path.resolve("./dist/"),
    filename: "[name]-bundle.js",
    globalObject: "this",
  },
  optimization: {
    splitChunks: {
      cacheGroups: {
        commons: {
          test: /[\\/]node_modules[\\/]/,
          name: "vendor",
          chunks: "all",
        },
      },
    },
  },
  module: {
    rules: [
      {
        test: /\.css$/i,
        use: [MiniCssExtractPlugin.loader, "css-loader"],
      },
      {
        test: /.tsx?/,
        use: "ts-loader",
        exclude: [/node_modules/, /\.css$/],
      },
    ],
  },
  resolve: {
    extensions: [".js", ".ts", ".jsx", ".tsx"],
    plugins: [new TsconfigPathsPlugin()],
  },
  plugins: [
    new webpack.ContextReplacementPlugin(/moment[/\\]locale$/, /en/),
    new CleanWebpackPlugin(),
    new CopyWebpackPlugin([
      { from: "./jumbo/static", to: "static/" },
      { from: "./jumbo/index.html" },
      { from: "./jumbo/manifest.json" },
    ]),
    new MiniCssExtractPlugin({
      filename: "[name].css",
      chunkFilename: "[name]-styles.css",
    }),
  ],
};
