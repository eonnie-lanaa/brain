import { describe, expect, it } from "vitest";
import { listTargets } from "../../src/browser/cdp.js";

const answering = (text: string) => (async () => new Response(text, { headers: { "content-type": "application/json" } })) as never;

describe("a tab list that names a key twice is unreadable", () => {
  it("refuses a repeated tab id or debugger address instead of the last one", async () => {
    await expect(listTargets("http://127.0.0.1:9222", answering('[{"id":"abc123","type":"page","url":"https://example.test"}]')))
      .resolves.toMatchObject([{ id: "abc123" }]);
    for (const bad of [
      '[{"id":"abc123","id":"def456","type":"page","url":"https://example.test"}]',
      '[{"id":"abc123","type":"page","url":"https://example.test","webSocketDebuggerUrl":"ws://127.0.0.1:9222/a","webSocketDebuggerUrl":"ws://127.0.0.1:9222/b"}]',
      '[{"id":"abc123","\\u0074ype":"other","type":"page","url":"https://example.test"}]',
    ]) {
      await expect(listTargets("http://127.0.0.1:9222", answering(bad)), bad).rejects.toThrow(/names a key twice/);
    }
  });
});
