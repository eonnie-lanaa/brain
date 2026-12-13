import { execFileSync } from "node:child_process";
import { join } from "node:path";
import { describe, expect, it } from "vitest";
import { DRIVER_SCRIPT } from "../../plugins/teeny-camoufox/index.js";

describe("the Camoufox driver's numbers are finite", () => {
  it("refuses NaN and Infinity instead of carrying them into the page", () => {
    const out = execFileSync("python3", ["-I", "-c", `import sys; sys.path.insert(0, ${JSON.stringify(join(DRIVER_SCRIPT, ".."))}); import driver as d
assert d._finite(5, "ms") == 5.0
for bad in [float("nan"), float("inf"), float("-inf"), True, "5", None]:
    try:
        d._finite(bad, "ms")
    except ValueError:
        pass
    else:
        raise AssertionError(bad)
print("ok")`], { encoding: "utf8" });
    expect(out.trim()).toBe("ok");
  });
});
