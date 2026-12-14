import { describe, expect, it } from "vitest";
import { checkDeclared, evaluateTransfer, mintAmount, type WalletPolicy } from "../../src/wallet/policy.js";

const policy = { automationEnabled: true, applyToInteractive: true, accounts: {}, assets: [{ chain: "evm", symbol: "USDC", perTxMaxRaw: 1000n }] } as WalletPolicy;
const quote = (amountRaw: string) => ({ quoteId: "q", chain: "evm", assetSymbol: "USDC", toAddress: "0xabc", amountRaw });

describe("a policy amount is at most 78 plain digits", () => {
  it("passes an ordinary amount and refuses an overlong one by name", () => {
    expect(() => evaluateTransfer(policy, quote("500"), [], 0)).not.toThrow();
    expect(() => evaluateTransfer(policy, quote("9".repeat(5000)), [], 0)).toThrow(/not an integer/);
    expect(() => evaluateTransfer(policy, quote("9".repeat(79)), [], 0)).toThrow(/not an integer/);
  });

  it("reads an overlong mint total as the huge sentinel and refuses an overlong debit", () => {
    expect(mintAmount({ mint: "m", amountRaw: "42" })).toBe(42n);
    expect(mintAmount({ mint: "m", amountRaw: "9".repeat(5000) })).toBe(10n ** 78n);
    expect(mintAmount({ mint: "m", amountRaw: "9".repeat(79) })).toBeGreaterThan(mintAmount({ mint: "m", amountRaw: "9".repeat(78) }));
    expect(() => checkDeclared({ totals: [] }, [{ mint: "m", amountRaw: "42" }])).not.toThrow();
    expect(() => checkDeclared({ totals: [] }, [{ mint: "m", amountRaw: "9".repeat(5000) }])).toThrow(/not a whole number/);
  });
});
