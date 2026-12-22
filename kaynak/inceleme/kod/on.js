globalThis.Buffer ??= class Buffer {
  static isBuffer() {
    return false;
  }
};
globalThis.process ??= { env: {}, versions: {} };
